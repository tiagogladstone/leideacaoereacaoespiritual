Já que definimos o hardware, vamos agora construir a "Alma Digital" da máquina.

Sendo você engenheiro mecatrônico, separei o software em dois níveis:
1.  **Firmware (Embedded C++ / Arduino Framework):** Roda no ESP32. É responsável pelo tempo real, geração precisa de onda (Core 0) e captura de entropia (Core 1).
2.  **Software de Bancada (Python):** Roda no seu PC. É responsável por receber o fluxo de dados UDP de alta velocidade, salvar o log bruto e, futuramente, gerar os Hashes.

---

### PARTE 1: O Firmware do ESP32 (Schumann & Entropia)
Copie e cole isso no **PlatformIO** ou **Arduino IDE**.

**Destaques de Engenharia:**
*   **Interrupção de Timer de Hardware:** Garante que a onda 7.83Hz nunca "engasgue", mesmo que o Wi-Fi demore para processar.
*   **Dual Core Real:** A tarefa de comunicação Wi-Fi não interfere na estabilidade do sinal gerado.
*   **UDP Burst:** Enviamos pacotes com 250 amostras por vez para não saturar a rede (enviar pacote a cada byte lido trava o microcontrolador).

```cpp
#include <Arduino.h>
#include <WiFi.h>
#include <WiFiUdp.h>
#include <driver/dac.h>

/* ================= CONFIGURAÇÕES ================= */
const char* ssid = "SEU_WIFI";
const char* password = "SUA_SENHA";
const char* udpAddress = "192.168.x.x"; // IP do SEU PC RODANDO PYTHON
const int udpPort = 4210;

// PINAGEM DO PROJETO ANTERIOR
#define PIN_DAC 25      // Saída para Bobina Schumann (Senoide)
#define PIN_ENTROPY 34  // Entrada do Amplificador (Ruído Avalanche)

// CONSTANTES FÍSICAS
// 7.83Hz com lookup table de 256 pontos
// Periodo = 1/7.83 = 127.7ms por ciclo completo
// Update Rate = 127.7ms / 256 pontos ~= 498 microssegundos
#define TIMER_INTERVAL_US 499 

/* ================= TABELA SENOIDAL ================= */
// Gerado para 8-bit DAC (0-255). 
// Cria uma senoide perfeita sem calcular float em tempo real.
const byte sineTable[256] = {
  128, 131, 134, 137, 140, 143, 146, 149, 152, 155, 158, 161, 164, 167, 170, 173,
  176, 179, 182, 184, 187, 190, 193, 195, 198, 200, 203, 205, 208, 210, 212, 215,
  217, 219, 221, 223, 225, 227, 229, 231, 232, 234, 236, 237, 239, 240, 242, 243,
  244, 245, 246, 247, 248, 249, 250, 250, 251, 252, 252, 253, 253, 253, 254, 254,
  254, 254, 254, 253, 253, 253, 252, 252, 251, 250, 250, 249, 248, 247, 246, 245,
  244, 243, 242, 240, 239, 237, 236, 234, 232, 231, 229, 227, 225, 223, 221, 219,
  217, 215, 212, 210, 208, 205, 203, 200, 198, 195, 193, 190, 187, 184, 182, 179,
  176, 173, 170, 167, 164, 161, 158, 155, 152, 149, 146, 143, 140, 137, 134, 131,
  128, 124, 121, 118, 115, 112, 109, 106, 103, 100, 97, 94, 91, 88, 85, 82,
  79, 76, 73, 71, 68, 65, 62, 60, 57, 55, 52, 50, 47, 45, 43, 40,
  38, 36, 34, 32, 30, 28, 26, 24, 23, 21, 19, 18, 16, 15, 13, 12,
  11, 10, 9, 8, 7, 6, 5, 5, 4, 3, 3, 2, 2, 2, 1, 1,
  1, 1, 1, 2, 2, 2, 3, 3, 4, 5, 5, 6, 7, 8, 9, 10,
  11, 12, 13, 15, 16, 18, 19, 21, 23, 24, 26, 28, 30, 32, 34, 36,
  38, 40, 43, 45, 47, 50, 52, 55, 57, 60, 62, 65, 68, 71, 73, 76,
  79, 82, 85, 88, 91, 94, 97, 100, 103, 106, 109, 112, 115, 118, 121, 124
};

/* ================= OBJETOS ================= */
hw_timer_t * timer = NULL;
volatile int waveIndex = 0;
WiFiUDP udp;

// Buffer para enviar dados em blocos (High Throughput)
#define BUFFER_SIZE 250 // Número de amostras por pacote UDP
uint16_t adcBuffer[BUFFER_SIZE];
int bufferIndex = 0;

/* ================= ROTINA INTERRUPÇÃO (CORE FÍSICA) ================= */
// Esta função roda sozinha, sem atrasos, gerando a onda
void IRAM_ATTR onTimer() {
  dacWrite(PIN_DAC, sineTable[waveIndex]);
  waveIndex++;
  if (waveIndex >= 256) {
    waveIndex = 0;
  }
}

void setup() {
  Serial.begin(115200);

  // 1. SETUP SCHUMANN WAVE (CORE FÍSICO)
  dacWrite(PIN_DAC, 128); // Começa no zero virtual
  timer = timerBegin(0, 80, true); // Timer 0, divisor 80 (usar microsegundos)
  timerAttachInterrupt(timer, &onTimer, true);
  timerAlarmWrite(timer, TIMER_INTERVAL_US, true); // Dispara a cada ~499us
  timerAlarmEnable(timer);

  // 2. SETUP WIFI (Para não ligar cabo USB que gera ruído)
  Serial.print("Conectando Wifi");
  WiFi.begin(ssid, password);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println(" Conectado!");
  
  // 3. SETUP HARDWARE I/O
  pinMode(PIN_ENTROPY, INPUT); // ADC com avalanche
  
  // Apenas confirma status visual
  Serial.println("Sistema REG-Schumann Inicializado.");
}

void loop() {
  // Loop de alta velocidade para capturar Entropia
  
  // Leitura ADC do ruído avalanche
  // No ESP32 o analogRead retorna 12-bit (0-4095)
  int val = analogRead(PIN_ENTROPY);
  
  adcBuffer[bufferIndex] = (uint16_t)val;
  bufferIndex++;

  // Quando encher o buffer, manda por rede
  if (bufferIndex >= BUFFER_SIZE) {
    udp.beginPacket(udpAddress, udpPort);
    udp.write((const uint8_t*)adcBuffer, BUFFER_SIZE * sizeof(uint16_t));
    udp.endPacket();
    
    // Reset buffer
    bufferIndex = 0;
  }
  
  // Pequeno delay para sample rate controlavel
  // Sem delay o ESP32 consegue ~10k amostras/s no loop, que é ótimo para entropia
  delayMicroseconds(100); 
}
```

---

### PARTE 2: O Software de Log e Verificação (Python)
Este script roda no PC. Ele escuta o UDP, grava os dados brutos num arquivo CSV (com precisão de microsegundos) e exibe estatísticas para você saber se o hardware está funcionando.

Você precisará de Python instalado.
Bibliotecas necessárias: `pip install colorama numpy` (se quiser fazer calculos complexos depois).

Salve como `reg_server.py`.

```python
import socket
import struct
import datetime
import csv
import sys
import os

# === CONFIGURAÇÃO ===
UDP_IP = "0.0.0.0" # Escuta de qualquer IP na rede local
UDP_PORT = 4210
FILENAME = f"REG_DATA_{datetime.datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.csv"

# Buffer (Tamanho que o Arduino envia: 250 ints de 2 bytes = 500 bytes)
PACKET_SIZE = 500 

print(f"--- SERVIDOR REG INICIADO ---")
print(f"Gravando em: {FILENAME}")
print(f"Escutando porta: {UDP_PORT}")

# Prepara arquivo CSV
with open(FILENAME, mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["Timestamp_Host", "Valor_Bruto"])

    # Abre Socket UDP
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind((UDP_IP, UDP_PORT))

    try:
        packet_count = 0
        while True:
            # Recebe pacote binário
            data, addr = sock.recvfrom(1024) # Buffer um pouco maior por segurança
            
            # Hora exata da chegada (Host time)
            t_now = datetime.datetime.now().isoformat()
            
            # Desempacota os dados binários do C++ (Little Endian, unsigned short)
            # 250 amostras por pacote
            count = len(data) // 2
            valores = struct.unpack(f'<{count}H', data) 
            
            # Salva no disco (Bloco de dados)
            # Salva cada linha? Ou um bloco grande?
            # Para raw data pesado, salvar bloco é melhor, mas vamos linha a linha para CSV simples
            rows = [[t_now, v] for v in valores]
            writer.writerows(rows)
            
            # Telemetria Visual (a cada 10 pacotes)
            packet_count += 1
            if packet_count % 10 == 0:
                # Mostra o último valor e média simples do pacote para calibração
                avg = sum(valores) / len(valores)
                print(f"pct#{packet_count} | Src: {addr[0]} | Média Pacote: {avg:.1f} | Ruído: {valores[-1]}", end='\r')
                
                # Check de ERRO DE HARDWARE
                if avg == 0 or avg > 4090:
                    print(f"\n[ALERTA] Sinal Saturado! Verifique ganho do Op-Amp ou cabo solto.")

    except KeyboardInterrupt:
        print("\n\nEncerrando captura.")
        print("Dados salvos com sucesso.")
        sock.close()
```

---

### PARTE 3: O Utilitário de HASH (Proof of Intent)

Como discutimos sobre a "prova irrefutável" (Double Blind), aqui está o script separado para gerar o **Timestamp de Intenção**.
Use este script ANTES da sessão.

1.  Digite a intenção.
2.  Ele gera um arquivo Hash que você pode postar no Twitter ou mandar num grupo do WhatsApp.
3.  Só depois você libera o texto original (o "unblind").

Salve como `gerar_prova.py`.

```python
import hashlib
import datetime
import json

print("=== GERADOR DE PROVA DE INTENÇÃO (BLOCKCHAIN STYLE) ===")
intencao = input("Digite a descrição da intenção e horário planejado:\n> ")

timestamp = datetime.datetime.now().isoformat()
conteudo_real = f"DATA: {timestamp}\nINTENÇÃO: {intencao}\n"

# Salva arquivo "Secreto" (Fica no seu PC)
nome_arquivo = f"INTENCAO_ORIGINAL_{timestamp.replace(':','-')}.txt"
with open(nome_arquivo, "w") as f:
    f.write(conteudo_real)

# Gera o Hash (Digital Signature)
hash_obj = hashlib.sha256(conteudo_real.encode())
hash_hex = hash_obj.hexdigest()

print("\n=== ARQUIVO PÚBLICO GERADO ===")
print("Arquivo original salvo. NÃO O MODIFIQUE.")
print("\nCOMPARTILHE APENAS ESTE CÓDIGO (HASH) AGORA:")
print("-" * 64)
print(hash_hex)
print("-" * 64)
print("\nIsso prova matematicamente que o texto existia antes do experimento,")
print("sem revelar o conteúdo aos analistas até a hora certa.")
```

### O Procedimento "Engenharia Reversa":

1.  **Montagem:** O Arduino liga, começa a pulsar o 7.83Hz (leds piscam se colocar leds) e medir o avalanche.
2.  **Server:** O PC começa a encher o HD com arquivos CSV cheios de números caóticos.
    *   *Verificação:* Os números devem ficar flutuando ao redor de 2048 (meio escala) se você fez o "Groud Virtual" de 1.65V no hardware corretamente.
3.  **A Prova:** Você roda o `gerar_prova.py`, pega o HASH, posta num grupo: "Sessão Teste 1: HASH 39a02..."
4.  **A Sessão:** Você senta lá, fecha o olho e foca.
5.  **Análise:** Depois, pegamos os CSVs e procuramos desvios matemáticos que coincidem com a hora escondida no arquivo texto do Hash.
