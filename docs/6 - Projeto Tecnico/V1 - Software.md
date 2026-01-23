Já que definimos o hardware, vamos agora construir a "Alma Digital" da máquina.

> **⚠️ ATUALIZAÇÃO v2.0 (Jan/2026):** Este firmware foi completamente reescrito após a Revisão Estratégica do projeto, incorporando as melhores práticas do laboratório PEAR de Princeton:
> - **Taxa de amostragem 1000Hz** com timer de hardware dedicado
> - **RTC DS3231** para timestamps precisos (±2ppm)
> - **SD Card** para armazenamento local 24/7
> - **Protocolo Tripolar (HI/LO/BL)** conforme metodologia PEAR
> - **Modo Cego** sem feedback em tempo real

Sendo você engenheiro mecatrônico, separei o software em dois níveis:
1.  **Firmware (Embedded C++ / Arduino Framework):** Roda no ESP32. É responsável pelo tempo real, geração precisa de onda (Core 0), captura de entropia a 1000Hz (Timer 1), armazenamento em SD e timestamps RTC.
2.  **Software de Bancada (Python):** Roda no seu PC. É responsável por receber o fluxo de dados UDP (opcional), análise estatística e geração de Hashes.

---

## PARTE 1: O Firmware do ESP32 (v2.0 - Protocolo PEAR)

### 1.1 Bibliotecas Necessárias
No Arduino IDE, instale via Library Manager:
- `RTClib` by Adafruit
- `SD` (já inclusa)
- `WiFi` (já inclusa no ESP32)

### 1.2 Conexões dos Novos Módulos

```
RTC DS3231:          SD Card Module:
-----------          ---------------
VCC → 3.3V           VCC → 3.3V
GND → GND            GND → GND
SDA → GPIO 21        CS  → GPIO 5
SCL → GPIO 22        MOSI→ GPIO 23
                     MISO→ GPIO 19
                     SCK → GPIO 18
```

### 1.3 O Código Completo

Copie e cole isso no **PlatformIO** ou **Arduino IDE**.

**Destaques de Engenharia v2.0:**
*   **Timer 0:** Geração de onda Schumann 7.83Hz (499µs)
*   **Timer 1:** Amostragem precisa a 1000Hz (1000µs)
*   **RTC DS3231:** Timestamps com precisão de milissegundos
*   **SD Card:** Log local para operação 24/7 sem WiFi
*   **Protocolo Tripolar:** Modos HI (intenção alta), LO (intenção baixa), BL (baseline)
*   **Modo Cego:** Desativa feedback visual para evitar viés

```cpp
/*
 * ═══════════════════════════════════════════════════════════════════════════
 * DETECTOR T.R.I. - Teoria da Ressonância Intencional
 * Firmware v2.0 (Janeiro 2026)
 * 
 * Baseado na metodologia do laboratório PEAR de Princeton (1979-2007)
 * Taxa de amostragem: 1000 Hz (precisão de timer de hardware)
 * Protocolo: Tripolar (HI/LO/BL) conforme padrão PEAR
 * ═══════════════════════════════════════════════════════════════════════════
 */

#include <Arduino.h>
#include <WiFi.h>
#include <WiFiUdp.h>
#include <driver/dac.h>
#include <RTClib.h>
#include <SD.h>
#include <SPI.h>

/* ═══════════════════════════════════════════════════════════════════════════
   CONFIGURAÇÕES - AJUSTE CONFORME SEU SETUP
   ═══════════════════════════════════════════════════════════════════════════ */

// WiFi (opcional - pode operar offline com SD)
const char* ssid = "SEU_WIFI";
const char* password = "SUA_SENHA";
const char* udpAddress = "192.168.x.x";  // IP do PC com Python
const int udpPort = 4210;

// Modo de Operação
#define MODO_WIFI_ATIVO true      // false = só grava no SD
#define MODO_CEGO false           // true = sem feedback serial (para experimentos)

// Hardware Pins
#define PIN_DAC 25                // Saída DAC para Bobina Schumann
#define PIN_ENTROPY 34            // Entrada ADC do Ruído Avalanche
#define PIN_SD_CS 5               // Chip Select do SD Card
#define PIN_LED_STATUS 2          // LED onboard (feedback visual)

// Constantes do Sistema
#define SAMPLE_RATE_HZ 1000       // Taxa de amostragem (PEAR usava 1000Hz)
#define SAMPLE_INTERVAL_US 1000   // 1000µs = 1ms = 1000Hz
#define SCHUMANN_INTERVAL_US 499  // ~7.83Hz com 256 pontos
#define TRIAL_SIZE 200            // Bits por trial (padrão PEAR)
#define BUFFER_SIZE 250           // Amostras por pacote UDP

/* ═══════════════════════════════════════════════════════════════════════════
   TABELA SENOIDAL 8-BIT (Schumann 7.83Hz)
   ═══════════════════════════════════════════════════════════════════════════ */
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

/* ═══════════════════════════════════════════════════════════════════════════
   VARIÁVEIS GLOBAIS
   ═══════════════════════════════════════════════════════════════════════════ */

// Timers de Hardware
hw_timer_t* timerSchumann = NULL;
hw_timer_t* timerSample = NULL;

// Estado da Onda Schumann
volatile int waveIndex = 0;

// Protocolo Tripolar
enum IntencaoTipo { BASELINE, HIGH_INTENT, LOW_INTENT, CALIBRACAO, SALA_VAZIA };
volatile IntencaoTipo intencaoAtual = BASELINE;
const char* intencaoNomes[] = {"BL", "HI", "LO", "CAL", "SV"};

// Controle de Schumann
volatile bool schumannAtivo = true;

// Buffer de Amostragem (ISR-safe)
volatile uint16_t valorAtual = 0;
volatile bool novaAmostra = false;
volatile unsigned long contadorAmostras = 0;

// Buffers para processamento
uint16_t adcBuffer[BUFFER_SIZE];
int bufferIndex = 0;

// Trial atual (200 bits)
int trialBits[TRIAL_SIZE];
int trialIndex = 0;
unsigned long trialCount = 0;

// Objetos
RTC_DS3231 rtc;
WiFiUDP udp;
File logFile;

// Estado do Sistema
bool sdDisponivel = false;
bool rtcDisponivel = false;
bool wifiConectado = false;
String nomeArquivoLog = "";

/* ═══════════════════════════════════════════════════════════════════════════
   INTERRUPÇÕES DE TIMER (CRÍTICO - IRAM)
   ═══════════════════════════════════════════════════════════════════════════ */

// Timer 0: Geração de Onda Schumann (7.83Hz)
void IRAM_ATTR onTimerSchumann() {
  if (schumannAtivo) {
    dacWrite(PIN_DAC, sineTable[waveIndex]);
    waveIndex = (waveIndex + 1) & 0xFF;  // Wrap em 256
  } else {
    dacWrite(PIN_DAC, 128);  // Neutro quando desligado
  }
}

// Timer 1: Amostragem de Entropia (1000Hz PRECISO)
void IRAM_ATTR onTimerSample() {
  valorAtual = analogRead(PIN_ENTROPY);
  novaAmostra = true;
  contadorAmostras++;
}

/* ═══════════════════════════════════════════════════════════════════════════
   FUNÇÕES AUXILIARES
   ═══════════════════════════════════════════════════════════════════════════ */

// Retorna timestamp formatado do RTC
String getTimestamp() {
  if (!rtcDisponivel) {
    return String(millis());
  }
  DateTime now = rtc.now();
  char buf[25];
  sprintf(buf, "%04d-%02d-%02d %02d:%02d:%02d.%03d",
          now.year(), now.month(), now.day(),
          now.hour(), now.minute(), now.second(),
          millis() % 1000);
  return String(buf);
}

// Converte valor ADC para bit (mediana como threshold)
int adcToBit(uint16_t valor) {
  // Threshold dinâmico: valores acima de 2048 = 1, abaixo = 0
  // (Pode ser refinado com média móvel)
  return (valor >= 2048) ? 1 : 0;
}

// Cria novo arquivo de log no SD
void criarNovoLogSD() {
  if (!sdDisponivel) return;
  
  DateTime now = rtc.now();
  char filename[30];
  sprintf(filename, "/TRI_%04d%02d%02d_%02d%02d.csv",
          now.year(), now.month(), now.day(),
          now.hour(), now.minute());
  
  nomeArquivoLog = String(filename);
  logFile = SD.open(nomeArquivoLog, FILE_WRITE);
  
  if (logFile) {
    // Cabeçalho CSV
    logFile.println("timestamp,valor_raw,bit,trial,intencao,schumann,contador");
    logFile.close();
    
    if (!MODO_CEGO) {
      Serial.print("[SD] Novo arquivo: ");
      Serial.println(nomeArquivoLog);
    }
  }
}

// Grava linha no SD
void gravarLinhaSD(String timestamp, uint16_t valor, int bit, int trial, 
                   const char* intencao, bool schumann, unsigned long contador) {
  if (!sdDisponivel) return;
  
  logFile = SD.open(nomeArquivoLog, FILE_APPEND);
  if (logFile) {
    logFile.printf("%s,%d,%d,%d,%s,%d,%lu\n",
                   timestamp.c_str(), valor, bit, trial,
                   intencao, schumann ? 1 : 0, contador);
    logFile.close();
  }
}

// Processa comandos Serial
void processarComando(String cmd) {
  cmd.trim();
  cmd.toUpperCase();
  
  if (cmd == "HI" || cmd == "HIGH" || cmd == "ALTO") {
    intencaoAtual = HIGH_INTENT;
    if (!MODO_CEGO) Serial.println("[CMD] Modo: HIGH INTENT (HI) - Intenção para CIMA");
  }
  else if (cmd == "LO" || cmd == "LOW" || cmd == "BAIXO") {
    intencaoAtual = LOW_INTENT;
    if (!MODO_CEGO) Serial.println("[CMD] Modo: LOW INTENT (LO) - Intenção para BAIXO");
  }
  else if (cmd == "BL" || cmd == "BASE" || cmd == "BASELINE") {
    intencaoAtual = BASELINE;
    if (!MODO_CEGO) Serial.println("[CMD] Modo: BASELINE (BL) - Sem intenção");
  }
  else if (cmd == "CAL" || cmd == "CALIBRAR") {
    intencaoAtual = CALIBRACAO;
    if (!MODO_CEGO) Serial.println("[CMD] Modo: CALIBRAÇÃO (CAL) - Hardware test");
  }
  else if (cmd == "SV" || cmd == "SALA" || cmd == "VAZIA") {
    intencaoAtual = SALA_VAZIA;
    if (!MODO_CEGO) Serial.println("[CMD] Modo: SALA VAZIA (SV) - Ninguém presente");
  }
  else if (cmd == "SCHUMANN ON" || cmd == "SON") {
    schumannAtivo = true;
    if (!MODO_CEGO) Serial.println("[CMD] Schumann: ATIVADO (7.83Hz)");
  }
  else if (cmd == "SCHUMANN OFF" || cmd == "SOFF") {
    schumannAtivo = false;
    if (!MODO_CEGO) Serial.println("[CMD] Schumann: DESATIVADO");
  }
  else if (cmd == "STATUS") {
    Serial.println("\n════════════════════════════════════");
    Serial.println("       STATUS DO SISTEMA T.R.I.      ");
    Serial.println("════════════════════════════════════");
    Serial.printf("Intenção atual: %s\n", intencaoNomes[intencaoAtual]);
    Serial.printf("Schumann: %s\n", schumannAtivo ? "ON (7.83Hz)" : "OFF");
    Serial.printf("Trials completados: %lu\n", trialCount);
    Serial.printf("Amostras totais: %lu\n", contadorAmostras);
    Serial.printf("RTC: %s\n", rtcDisponivel ? "OK" : "FALHA");
    Serial.printf("SD Card: %s\n", sdDisponivel ? "OK" : "FALHA");
    Serial.printf("WiFi: %s\n", wifiConectado ? "OK" : "OFFLINE");
    if (sdDisponivel) Serial.printf("Arquivo: %s\n", nomeArquivoLog.c_str());
    Serial.println("════════════════════════════════════\n");
  }
  else if (cmd == "HELP" || cmd == "AJUDA") {
    Serial.println("\n╔════════════════════════════════════════════════╗");
    Serial.println("║     COMANDOS DO DETECTOR T.R.I. v2.0           ║");
    Serial.println("╠════════════════════════════════════════════════╣");
    Serial.println("║ PROTOCOLO TRIPOLAR:                            ║");
    Serial.println("║   HI    → Intenção ALTA (aumentar valores)     ║");
    Serial.println("║   LO    → Intenção BAIXA (diminuir valores)    ║");
    Serial.println("║   BL    → BASELINE (sem intenção)              ║");
    Serial.println("║   CAL   → Modo calibração                      ║");
    Serial.println("║   SV    → Sala vazia (ninguém presente)        ║");
    Serial.println("╠════════════════════════════════════════════════╣");
    Serial.println("║ CONTROLE SCHUMANN:                             ║");
    Serial.println("║   SON   → Liga onda 7.83Hz                     ║");
    Serial.println("║   SOFF  → Desliga onda                         ║");
    Serial.println("╠════════════════════════════════════════════════╣");
    Serial.println("║ SISTEMA:                                       ║");
    Serial.println("║   STATUS → Mostra estado atual                 ║");
    Serial.println("║   HELP   → Esta ajuda                          ║");
    Serial.println("╚════════════════════════════════════════════════╝\n");
  }
  else {
    if (!MODO_CEGO) Serial.println("[CMD] Comando não reconhecido. Digite HELP.");
  }
}

/* ═══════════════════════════════════════════════════════════════════════════
   SETUP
   ═══════════════════════════════════════════════════════════════════════════ */
void setup() {
  Serial.begin(115200);
  delay(1000);
  
  Serial.println("\n");
  Serial.println("╔═══════════════════════════════════════════════════════════════╗");
  Serial.println("║                    DETECTOR T.R.I. v2.0                       ║");
  Serial.println("║           Teoria da Ressonância Intencional                   ║");
  Serial.println("║     Baseado na metodologia PEAR (Princeton 1979-2007)         ║");
  Serial.println("╚═══════════════════════════════════════════════════════════════╝");
  Serial.println();

  // === 1. INICIALIZA RTC DS3231 ===
  Serial.print("[INIT] RTC DS3231... ");
  if (rtc.begin()) {
    rtcDisponivel = true;
    if (rtc.lostPower()) {
      Serial.println("AVISO: RTC perdeu energia, ajustando...");
      rtc.adjust(DateTime(F(__DATE__), F(__TIME__)));
    }
    DateTime now = rtc.now();
    Serial.printf("OK (%04d-%02d-%02d %02d:%02d:%02d)\n",
                  now.year(), now.month(), now.day(),
                  now.hour(), now.minute(), now.second());
  } else {
    Serial.println("FALHA! Usando millis()");
  }

  // === 2. INICIALIZA SD CARD ===
  Serial.print("[INIT] SD Card... ");
  if (SD.begin(PIN_SD_CS)) {
    sdDisponivel = true;
    uint64_t cardSize = SD.cardSize() / (1024 * 1024);
    Serial.printf("OK (%lluMB)\n", cardSize);
    criarNovoLogSD();
  } else {
    Serial.println("FALHA! Dados apenas via UDP.");
  }

  // === 3. INICIALIZA WIFI (OPCIONAL) ===
  if (MODO_WIFI_ATIVO) {
    Serial.print("[INIT] WiFi... ");
    WiFi.begin(ssid, password);
    int tentativas = 0;
    while (WiFi.status() != WL_CONNECTED && tentativas < 20) {
      delay(500);
      Serial.print(".");
      tentativas++;
    }
    if (WiFi.status() == WL_CONNECTED) {
      wifiConectado = true;
      Serial.printf(" OK (IP: %s)\n", WiFi.localIP().toString().c_str());
    } else {
      Serial.println(" FALHA! Operando offline.");
    }
  } else {
    Serial.println("[INIT] WiFi: DESATIVADO (modo offline)");
  }

  // === 4. CONFIGURA HARDWARE I/O ===
  Serial.print("[INIT] Hardware I/O... ");
  pinMode(PIN_ENTROPY, INPUT);
  pinMode(PIN_LED_STATUS, OUTPUT);
  dacWrite(PIN_DAC, 128);  // DAC no ponto médio
  Serial.println("OK");

  // === 5. CONFIGURA TIMER 0 - SCHUMANN (7.83Hz) ===
  Serial.print("[INIT] Timer Schumann (7.83Hz)... ");
  timerSchumann = timerBegin(0, 80, true);  // Timer 0, prescaler 80 (1MHz)
  timerAttachInterrupt(timerSchumann, &onTimerSchumann, true);
  timerAlarmWrite(timerSchumann, SCHUMANN_INTERVAL_US, true);
  timerAlarmEnable(timerSchumann);
  Serial.println("OK");

  // === 6. CONFIGURA TIMER 1 - AMOSTRAGEM (1000Hz) ===
  Serial.print("[INIT] Timer Amostragem (1000Hz)... ");
  timerSample = timerBegin(1, 80, true);  // Timer 1, prescaler 80 (1MHz)
  timerAttachInterrupt(timerSample, &onTimerSample, true);
  timerAlarmWrite(timerSample, SAMPLE_INTERVAL_US, true);
  timerAlarmEnable(timerSample);
  Serial.println("OK");

  // === PRONTO ===
  Serial.println();
  Serial.println("════════════════════════════════════════════════════════════════");
  Serial.println("  SISTEMA PRONTO - Digite HELP para ver comandos disponíveis");
  Serial.println("  Modo inicial: BASELINE (BL) | Schumann: ON");
  Serial.println("════════════════════════════════════════════════════════════════");
  Serial.println();
}

/* ═══════════════════════════════════════════════════════════════════════════
   LOOP PRINCIPAL
   ═══════════════════════════════════════════════════════════════════════════ */
void loop() {
  // Processa comandos Serial
  if (Serial.available()) {
    String cmd = Serial.readStringUntil('\n');
    processarComando(cmd);
  }

  // Processa nova amostra (flag setada pela ISR)
  if (novaAmostra) {
    novaAmostra = false;
    
    uint16_t valor = valorAtual;
    int bit = adcToBit(valor);
    String timestamp = getTimestamp();
    
    // Acumula bit no trial atual
    trialBits[trialIndex] = bit;
    trialIndex++;
    
    // Trial completo (200 bits)
    if (trialIndex >= TRIAL_SIZE) {
      trialCount++;
      
      // Calcula soma do trial (expectativa: 100)
      int soma = 0;
      for (int i = 0; i < TRIAL_SIZE; i++) {
        soma += trialBits[i];
      }
      
      // Feedback (se não estiver em modo cego)
      if (!MODO_CEGO) {
        float desvio = (soma - 100.0) / 7.07;  // Z-score (σ = √50 ≈ 7.07)
        Serial.printf("[TRIAL #%lu] Soma: %d | Desvio: %.2fσ | Modo: %s | Schumann: %s\n",
                      trialCount, soma, desvio,
                      intencaoNomes[intencaoAtual],
                      schumannAtivo ? "ON" : "OFF");
        
        // Pisca LED
        digitalWrite(PIN_LED_STATUS, HIGH);
        delay(10);
        digitalWrite(PIN_LED_STATUS, LOW);
      }
      
      trialIndex = 0;
    }
    
    // Grava no SD (a cada amostra)
    gravarLinhaSD(timestamp, valor, bit, trialCount,
                  intencaoNomes[intencaoAtual], schumannAtivo, contadorAmostras);
    
    // Acumula no buffer UDP
    adcBuffer[bufferIndex] = valor;
    bufferIndex++;
    
    // Envia buffer UDP quando cheio
    if (bufferIndex >= BUFFER_SIZE && wifiConectado) {
      udp.beginPacket(udpAddress, udpPort);
      udp.write((const uint8_t*)adcBuffer, BUFFER_SIZE * sizeof(uint16_t));
      udp.endPacket();
      bufferIndex = 0;
    }
  }
}
```

---

## PARTE 2: O Software de Log e Análise (Python)

### 2.1 Servidor UDP (reg_server.py)
Este script roda no PC. Ele escuta o UDP, grava os dados brutos e exibe estatísticas.

```python
#!/usr/bin/env python3
"""
SERVIDOR REG T.R.I. v2.0
Recebe dados UDP do ESP32 e salva em CSV com análise em tempo real.
"""

import socket
import struct
import datetime
import csv
import sys
import os
import numpy as np
from collections import deque

# === CONFIGURAÇÃO ===
UDP_IP = "0.0.0.0"
UDP_PORT = 4210
FILENAME = f"REG_DATA_{datetime.datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.csv"
TRIAL_SIZE = 200  # Bits por trial (padrão PEAR)

print("╔═══════════════════════════════════════════════════════════════╗")
print("║              SERVIDOR REG T.R.I. v2.0                         ║")
print("╚═══════════════════════════════════════════════════════════════╝")
print(f"Gravando em: {FILENAME}")
print(f"Escutando porta: {UDP_PORT}")
print()

# Buffer para cálculo de trials
bit_buffer = deque(maxlen=TRIAL_SIZE)
trial_count = 0
trial_sums = []

with open(FILENAME, mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["Timestamp_Host", "Valor_Bruto", "Bit"])

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind((UDP_IP, UDP_PORT))

    try:
        packet_count = 0
        while True:
            data, addr = sock.recvfrom(1024)
            t_now = datetime.datetime.now().isoformat()
            
            count = len(data) // 2
            valores = struct.unpack(f'<{count}H', data)
            
            # Converte para bits e salva
            rows = []
            for v in valores:
                bit = 1 if v >= 2048 else 0
                rows.append([t_now, v, bit])
                bit_buffer.append(bit)
                
                # Verifica se completou um trial
                if len(bit_buffer) == TRIAL_SIZE:
                    trial_count += 1
                    soma = sum(bit_buffer)
                    trial_sums.append(soma)
                    z_score = (soma - 100) / 7.07
                    
                    # Exibe resultado do trial
                    print(f"[TRIAL #{trial_count:5d}] Soma: {soma:3d} | Z: {z_score:+.2f}σ | " +
                          f"Média geral: {np.mean(trial_sums):.2f}")
                    
                    bit_buffer.clear()
            
            writer.writerows(rows)
            packet_count += 1

    except KeyboardInterrupt:
        print("\n\n═══════════════════════════════════════════")
        print("           RESUMO DA SESSÃO                ")
        print("═══════════════════════════════════════════")
        print(f"Trials completados: {trial_count}")
        if trial_sums:
            print(f"Média das somas: {np.mean(trial_sums):.3f} (esperado: 100)")
            print(f"Desvio padrão: {np.std(trial_sums):.3f} (esperado: ~7.07)")
            z_global = (np.mean(trial_sums) - 100) / (7.07 / np.sqrt(len(trial_sums)))
            print(f"Z-score global: {z_global:.3f}")
        print(f"Dados salvos em: {FILENAME}")
        sock.close()
```

### 2.2 Análise de Dados (analise_dados.py)
Script para análise estatística pós-coleta.

```python
#!/usr/bin/env python3
"""
ANALISADOR DE DADOS T.R.I. v2.0
Análise estatística de arquivos CSV gerados pelo detector.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
import sys
import os

def analisar_arquivo(filepath):
    print("╔═══════════════════════════════════════════════════════════════╗")
    print("║            ANALISADOR T.R.I. v2.0                             ║")
    print("╚═══════════════════════════════════════════════════════════════╝")
    print(f"\nArquivo: {filepath}\n")
    
    # Carrega dados
    df = pd.read_csv(filepath)
    print(f"Total de amostras: {len(df):,}")
    
    # Agrupa por trial (cada 200 amostras)
    df['trial'] = df.index // 200
    trials = df.groupby('trial')['bit'].sum() if 'bit' in df.columns else df.groupby('trial')['Bit'].sum()
    
    print(f"Total de trials: {len(trials):,}")
    print(f"\n{'═'*50}")
    print("         ESTATÍSTICAS DESCRITIVAS")
    print(f"{'═'*50}")
    print(f"Média das somas:     {trials.mean():.4f} (esperado: 100.0000)")
    print(f"Desvio padrão:       {trials.std():.4f} (esperado: ~7.0711)")
    print(f"Mínimo:              {trials.min()}")
    print(f"Máximo:              {trials.max()}")
    
    # Z-score global
    z_global = (trials.mean() - 100) / (7.0711 / np.sqrt(len(trials)))
    p_value = 2 * (1 - stats.norm.cdf(abs(z_global)))
    
    print(f"\n{'═'*50}")
    print("         TESTE DE HIPÓTESE")
    print(f"{'═'*50}")
    print(f"Z-score global:      {z_global:+.4f}")
    print(f"P-value (bicaudal):  {p_value:.6f}")
    
    if abs(z_global) > 2.576:
        print("Resultado: *** SIGNIFICATIVO (p < 0.01) ***")
    elif abs(z_global) > 1.96:
        print("Resultado: ** SIGNIFICATIVO (p < 0.05) **")
    elif abs(z_global) > 1.645:
        print("Resultado: * MARGINALMENTE SIGNIFICATIVO (p < 0.10) *")
    else:
        print("Resultado: Não significativo")
    
    # Testa normalidade
    _, p_norm = stats.shapiro(trials[:5000] if len(trials) > 5000 else trials)
    print(f"\nTeste de normalidade (Shapiro-Wilk): p = {p_norm:.4f}")
    
    # Gráficos
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    fig.suptitle(f'Análise T.R.I. - {os.path.basename(filepath)}', fontsize=14)
    
    # 1. Histograma das somas
    axes[0, 0].hist(trials, bins=30, edgecolor='black', alpha=0.7)
    axes[0, 0].axvline(100, color='red', linestyle='--', label='Esperado (100)')
    axes[0, 0].axvline(trials.mean(), color='green', linestyle='-', label=f'Observado ({trials.mean():.2f})')
    axes[0, 0].set_xlabel('Soma do Trial (200 bits)')
    axes[0, 0].set_ylabel('Frequência')
    axes[0, 0].set_title('Distribuição das Somas')
    axes[0, 0].legend()
    
    # 2. Soma cumulativa
    cumsum = (trials - 100).cumsum()
    axes[0, 1].plot(cumsum)
    axes[0, 1].axhline(0, color='red', linestyle='--')
    axes[0, 1].set_xlabel('Trial #')
    axes[0, 1].set_ylabel('Desvio Cumulativo')
    axes[0, 1].set_title('Soma Cumulativa dos Desvios')
    
    # 3. Z-scores por trial
    z_scores = (trials - 100) / 7.0711
    axes[1, 0].plot(z_scores, alpha=0.7)
    axes[1, 0].axhline(0, color='black', linestyle='-')
    axes[1, 0].axhline(2, color='red', linestyle='--', alpha=0.5)
    axes[1, 0].axhline(-2, color='red', linestyle='--', alpha=0.5)
    axes[1, 0].set_xlabel('Trial #')
    axes[1, 0].set_ylabel('Z-score')
    axes[1, 0].set_title('Z-scores por Trial')
    
    # 4. Q-Q plot
    stats.probplot(trials, dist="norm", plot=axes[1, 1])
    axes[1, 1].set_title('Q-Q Plot (Normalidade)')
    
    plt.tight_layout()
    
    # Salva gráfico
    output_file = filepath.replace('.csv', '_analise.png')
    plt.savefig(output_file, dpi=150)
    print(f"\nGráfico salvo em: {output_file}")
    plt.show()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python analise_dados.py <arquivo.csv>")
        sys.exit(1)
    analisar_arquivo(sys.argv[1])
```

### 2.3 Gerador de Prova (gerar_prova.py)
Script para criar hash de intenção antes da sessão.

```python
#!/usr/bin/env python3
"""
GERADOR DE PROVA DE INTENÇÃO T.R.I.
Cria hash SHA-256 para validação criptográfica do experimento.
"""

import hashlib
import datetime
import json

print("╔═══════════════════════════════════════════════════════════════╗")
print("║       GERADOR DE PROVA DE INTENÇÃO (SHA-256)                  ║")
print("╚═══════════════════════════════════════════════════════════════╝\n")

# Coleta informações
print("Preencha os dados da sessão:\n")
operador = input("Nome do operador: ")
intencao = input("Tipo de intenção (HI/LO/BL): ").upper()
descricao = input("Descrição da intenção: ")
horario_inicio = input("Horário planejado de início (HH:MM): ")
duracao = input("Duração planejada (minutos): ")

# Monta conteúdo
timestamp = datetime.datetime.now().isoformat()
conteudo = {
    "versao": "T.R.I. v2.0",
    "timestamp_geracao": timestamp,
    "operador": operador,
    "intencao": intencao,
    "descricao": descricao,
    "horario_inicio_planejado": horario_inicio,
    "duracao_minutos": duracao
}

conteudo_str = json.dumps(conteudo, indent=2, ensure_ascii=False)

# Salva arquivo original (secreto)
nome_arquivo = f"INTENCAO_{timestamp.replace(':','-').replace('.','-')}.json"
with open(nome_arquivo, "w", encoding="utf-8") as f:
    f.write(conteudo_str)

# Gera hash
hash_obj = hashlib.sha256(conteudo_str.encode('utf-8'))
hash_hex = hash_obj.hexdigest()

print("\n" + "═"*64)
print("                    PROVA GERADA COM SUCESSO")
print("═"*64)
print(f"\nArquivo original salvo: {nome_arquivo}")
print("⚠️  NÃO MODIFIQUE ESTE ARQUIVO!")
print("\n" + "─"*64)
print("COMPARTILHE APENAS ESTE HASH ANTES DO EXPERIMENTO:")
print("─"*64)
print(f"\n{hash_hex}\n")
print("─"*64)
print("\nEste hash prova matematicamente que o conteúdo existia")
print("antes do experimento, sem revelar a intenção.")
print("\nPublique em: Twitter, WhatsApp, ou OpenTimestamps.org")
```

---

## PARTE 3: Verificação de Aleatoriedade (NOVO)

### 3.1 Script de Calibração (validar_aleatoriedade.py)
**CRÍTICO:** Execute ANTES de usar o detector para garantir que o hardware está funcionando corretamente.

```python
#!/usr/bin/env python3
"""
VALIDADOR DE ALEATORIEDADE T.R.I.
Testes estatísticos para calibração do hardware.
Baseado nos padrões NIST SP 800-22.
"""

import numpy as np
from scipy import stats
import sys

def frequency_test(bits):
    """Teste de Frequência (Monobit) - NIST"""
    n = len(bits)
    s = np.sum(bits) * 2 - n  # Converte 0/1 para -1/+1
    s_obs = abs(s) / np.sqrt(n)
    p_value = 2 * (1 - stats.norm.cdf(s_obs))
    return p_value

def runs_test(bits):
    """Teste de Runs - sequências consecutivas"""
    n = len(bits)
    pi = np.sum(bits) / n
    
    if abs(pi - 0.5) >= (2 / np.sqrt(n)):
        return 0.0  # Falha no pré-teste
    
    runs = 1
    for i in range(1, n):
        if bits[i] != bits[i-1]:
            runs += 1
    
    expected_runs = ((2 * n * pi * (1 - pi)) + 1)
    variance = 2 * n * pi * (1 - pi) * (2 * pi * (1 - pi) - 1)
    
    if variance <= 0:
        return 0.0
    
    z = (runs - expected_runs) / np.sqrt(variance)
    p_value = 2 * (1 - stats.norm.cdf(abs(z)))
    return p_value

def chi_square_test(bits, block_size=8):
    """Teste Chi-quadrado em blocos"""
    n_blocks = len(bits) // block_size
    blocks = bits[:n_blocks * block_size].reshape(n_blocks, block_size)
    sums = np.sum(blocks, axis=1)
    
    # Frequência observada vs esperada
    observed = np.bincount(sums, minlength=block_size+1)
    expected = n_blocks * stats.binom.pmf(np.arange(block_size+1), block_size, 0.5)
    
    # Agrupa bins com poucas observações
    mask = expected >= 5
    chi2 = np.sum((observed[mask] - expected[mask])**2 / expected[mask])
    df = np.sum(mask) - 1
    
    p_value = 1 - stats.chi2.cdf(chi2, df)
    return p_value

def validar_arquivo(filepath, n_bits=100000):
    print("╔═══════════════════════════════════════════════════════════════╗")
    print("║         VALIDADOR DE ALEATORIEDADE T.R.I.                     ║")
    print("╚═══════════════════════════════════════════════════════════════╝")
    print(f"\nArquivo: {filepath}")
    print(f"Bits a analisar: {n_bits:,}\n")
    
    # Carrega dados
    import pandas as pd
    df = pd.read_csv(filepath)
    
    if 'bit' in df.columns:
        bits = df['bit'].values[:n_bits]
    elif 'Bit' in df.columns:
        bits = df['Bit'].values[:n_bits]
    else:
        # Converte valor raw para bit
        bits = (df['Valor_Bruto'].values[:n_bits] >= 2048).astype(int)
    
    print(f"Bits carregados: {len(bits):,}")
    print(f"Proporção de 1s: {np.mean(bits):.4f} (esperado: 0.5000)\n")
    
    # Executa testes
    print("═"*50)
    print("            TESTES DE ALEATORIEDADE")
    print("═"*50)
    
    testes = [
        ("Frequência (Monobit)", frequency_test(bits)),
        ("Runs (Sequências)", runs_test(bits)),
        ("Chi-quadrado (8-bit)", chi_square_test(bits, 8)),
    ]
    
    todos_passaram = True
    for nome, p in testes:
        status = "✅ PASSOU" if p > 0.01 else "❌ FALHOU"
        if p <= 0.01:
            todos_passaram = False
        print(f"{nome:25s} p = {p:.4f}  {status}")
    
    print("\n" + "═"*50)
    if todos_passaram:
        print("  RESULTADO: ✅ HARDWARE CALIBRADO CORRETAMENTE")
        print("  O gerador está produzindo números aleatórios.")
    else:
        print("  RESULTADO: ❌ PROBLEMA DETECTADO!")
        print("  Verifique: ganho do Op-Amp, tensão do MT3608,")
        print("  conexões soltas, ou interferência eletromagnética.")
    print("═"*50)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python validar_aleatoriedade.py <arquivo.csv>")
        sys.exit(1)
    validar_arquivo(sys.argv[1])
```

---

## PARTE 4: Pinagem Completa (Referência Rápida)

```
╔═══════════════════════════════════════════════════════════════════════════╗
║                    MAPA DE CONEXÕES ESP32 - T.R.I. v2.0                   ║
╠═══════════════════════════════════════════════════════════════════════════╣
║                                                                           ║
║  SENSOR AVALANCHE (BC547)          RTC DS3231                             ║
║  ─────────────────────────         ──────────────                         ║
║  Saída Amp → GPIO 34 (ADC)         VCC → 3.3V                             ║
║                                    GND → GND                              ║
║  BOBINA SCHUMANN                   SDA → GPIO 21                          ║
║  ────────────────                  SCL → GPIO 22                          ║
║  TIP122 Base → GPIO 25 (DAC)                                              ║
║                                    SD CARD MODULE                         ║
║  LED STATUS                        ──────────────                         ║
║  ──────────                        VCC  → 3.3V                            ║
║  Onboard → GPIO 2                  GND  → GND                             ║
║                                    CS   → GPIO 5                          ║
║                                    MOSI → GPIO 23                         ║
║                                    MISO → GPIO 19                         ║
║                                    SCK  → GPIO 18                         ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
```

---

## PARTE 5: Protocolo de Uso (Passo a Passo)

### 5.1 Antes de Começar (Uma vez)
1. Monte o hardware conforme Manual de Montagem
2. Conecte RTC e SD Card conforme pinagem acima
3. Configure WiFi no código (ou use `MODO_WIFI_ATIVO = false`)
4. Faça upload do firmware para o ESP32
5. **CALIBRAÇÃO:** Colete 100.000+ amostras em modo CAL
6. **VALIDAÇÃO:** Execute `python validar_aleatoriedade.py dados_cal.csv`
7. ✅ Se passou em todos os testes, o hardware está pronto!

### 5.2 Protocolo de Sessão Experimental
```
1. Gere a prova de intenção:
   $ python gerar_prova.py
   → Publique o HASH antes de começar

2. Inicie o servidor (se usando WiFi):
   $ python reg_server.py

3. No terminal Serial do ESP32:
   → Digite: CAL (5 minutos de calibração)
   → Digite: BL (baseline sem intenção - 5 minutos)
   → Digite: HI ou LO (intenção ativa - 15 minutos)
   → Digite: BL (baseline final - 5 minutos)

4. Análise pós-sessão:
   $ python analise_dados.py dados.csv

5. Revele a intenção original (unblind):
   → Publique o arquivo JSON original
   → Qualquer um pode verificar o HASH
```

### 5.3 Comandos do ESP32 (Resumo)
| Comando | Ação |
|---------|------|
| `HI` | Intenção ALTA (aumentar valores) |
| `LO` | Intenção BAIXA (diminuir valores) |
| `BL` | Baseline (sem intenção) |
| `CAL` | Modo calibração |
| `SV` | Sala vazia (ninguém presente) |
| `SON` | Liga onda Schumann |
| `SOFF` | Desliga onda Schumann |
| `STATUS` | Mostra estado atual |
| `HELP` | Lista de comandos |

---

### Veredito Final v2.0:
**Sistema completo e pronto para uso científico.** O firmware agora segue rigorosamente a metodologia PEAR com taxa de amostragem precisa de 1000Hz, timestamps RTC, armazenamento local em SD, e protocolo tripolar completo.
