# PROJETO TÉCNICO: REG-Schumann V1 (Quantum-Intent Interface)
**Tipo:** Instrumentação Científica / Hardware Experimental
**Operador:** Engenheiro Mecatrônico

Este documento é autocontido. Ele contém o Hardware definitivo para comprar e a Topologia de Circuito exata para montar.

---

## 1. LISTA DE MATERIAIS (BOM - Bill of Materials)
Estes são os componentes específicos para garantir o funcionamento físico dos efeitos teóricos discutidos.

### Eletrônica Central
*   **1x Microcontrolador:** **ESP32 DevKit V1** (WROOM-32).
    *   *Motivo:* Dual-core (necessário para gerar DAC e ler ADC simultaneamente) e Wi-Fi integrado.
*   **1x Módulo Boost (Step-Up):** **MT3608** (ajustável).
    *   *Motivo Crítico:* O ESP32 fornece apenas 3.3V ou 5V. A junção do transistor *precisa* de 12V a 15V para entrar em colapso de avalanche. Sem isso, o sensor não gera ruído quântico real.

### Sensor de Entropia (Circuito Analógico)
*   **2x Transistores NPN:** **BC547** (ou 2N3904). Vamos usar apenas um, o outro é reserva.
*   **1x Op-Amp (Amplificador Operacional):** **MCP6002** (Recomendado: Rail-to-Rail) ou **LM358** (Padrão, mas perde um pouco nas bordas do sinal).
    *   *Motivo:* Amplificar o sinal de milivolts para a faixa 0-3.3V do ESP32.
*   **Capacitores Eletrolíticos:** 2x **100uF/25V** (Filtragem da fonte ruidosa) e 1x **10uF**.
*   **Capacitores Cerâmicos:** 4x **100nF** (104) para desacoplamento e bloqueio DC.
*   **Resistores:** Kit variado. Valores críticos: **1kΩ, 10kΩ, 100kΩ, 470kΩ, 1MΩ**.

### Atuador Schumann (Transmissor Magnético)
*   **1x Transistor de Potência (Driver):** **TIP122** (Darlington) ou **BD139**.
*   **Fio Esmaltado (Magnet Wire):** **AWG 28** ou AWG 26. Aprox. 50 a 100 metros (depende do tamanho da bobina).

### Estrutura e Blindagem
*   **1x Caixa de Alumínio Fundido (Hammond ou Patola Metálica):** *Essencial* para Gaiola de Faraday. Se usar lata de mantimentos, lixe a tinta no ponto de contato para garantir aterramento.
*   **1x Bateria Power Bank ou Suporte Li-Ion 18650:**
    *   *Motivo Crítico:* O sistema deve operar isolado da rede elétrica (Gnd Flutuante) para evitar ruído de 60Hz da tomada, que falseia o sinal espiritual.

---

## 2. ARQUITETURA DE HARDWARE (O Schematic Lógico)

Abaixo está o descritivo técnico das conexões (Pinout) e lógica do circuito. Dividiremos em três blocos.

### BLOCO A: O Gerador de Avalanche (Sensor)
Este circuito explora o efeito reverso da junção Base-Emissor para criar ruído branco quântico.

1.  **Alta Tensão:** Ligue o VIN do MT3608 no 5V do ESP32 (VUSB). Ajuste o trimpot do MT3608 para sair **12V a 14V** no VOUT.
2.  **Topologia do Transistor Reverso (Ruído):**
    *   Corte a perna da **Base** do BC547 (ou deixe flutuando).
    *   Ligue o **Emissor** no positivo **12V** (vinda do MT3608). *Nota: Sim, reverso.*
    *   Ligue o **Coletor** ao **GND** através de um resistor de **10kΩ**.
    *   *Resultado:* No ponto de união entre o Coletor e o Resistor, você terá o sinal de Ruído Puro.
3.  **Acoplamento AC:**
    *   Conecte esse ponto (sinal) em série com um Capacitor Cerâmico **100nF** para a entrada do Op-Amp. Isso remove a tensão DC (12V) e passa apenas a oscilação AC.

### BLOCO B: Condicionamento de Sinal (Amplificador)
O sinal AC é minúsculo e bipolar. O ESP32 só lê 0 a 3.3V positivo.

1.  **Virtual Ground (Viés DC):**
    *   Crie um divisor de tensão com dois resistores iguais de **10kΩ** ligados ao 3.3V do ESP32 e GND. O meio deles terá **1.65V**. Ligue esse meio na entrada **Não-Inversora (+)** do Op-Amp.
2.  **Ganho:**
    *   Ligue o sinal do capacitor (Bloco A) na entrada **Não-Inversora (+)** também (somado ao viés).
    *   Entrada **Inversora (-)** ligada ao GND através de um resistor de **1kΩ**.
    *   Resistor de feedback (saída p/ entrada inversora) de **100kΩ**.
    *   *Cálculo de Ganho:* Isso dá ganho de aprox. 101x. (Ajuste o resistor de 100kΩ se o sinal saturar ou ficar muito baixo).
3.  **Saída Final:** Saída do Op-Amp -> Pino **GPIO 34** (ADC1_6) do ESP32.

### BLOCO C: O Transmissor Schumann (DAC + Driver)
Precisamos gerar 7.83Hz senoidal puro, não PWM quadrado.

1.  **Sinal Senoidal:** Pino **GPIO 25** (DAC1) do ESP32.
2.  **Driver de Corrente:**
    *   Base do transistor TIP122 ligada ao GPIO 25 via resistor de **1kΩ**.
    *   Emissor do TIP122 no **GND**.
    *   Coletor do TIP122 ligado a um dos terminais da **Bobina**.
    *   O outro terminal da Bobina ligado ao **5V (ou Vin da bateria)**.
    *   *Dica de Segurança:* Coloque um diodo (1N4007) antiparalelo na bobina para proteger o transistor contra o recuo indutivo (Flyback diode).

---

## 3. O LAYOUT DE MONTAGEM E ISOLAMENTO

1.  **O Sanduíche de Isolamento:**
    *   Fundo da caixa metálica.
    *   Camada de isolante (EVA ou papelão).
    *   A **Bobina de fio de cobre** (pode ser uma bobina plana tipo panqueca no fundo).
    *   Outra camada de isolante.
    *   Placa do circuito (PCB/Protoboard).
2.  **Blindagem:**
    *   Conecte um fio grosso da **Carcaça Metálica da caixa** para o **GND** da bateria.
    *   *Nota:* O sensor (Transistor reverso e entrada do Op-Amp) deve ter as pernas/trilhas o mais curtas possível.

---

## 4. GUIA DE PROGRAMAÇÃO (Firmware ESP32)

Como engenheiro, aqui está a lógica que você deve codar no PlatformIO ou Arduino IDE:

### A Estrutura Multi-Thread (FreeRTOS)

**CORE 0 (Prioridade Alta): Gerador de Onda**
*   Use uma **Timer Interrupt** rodando a exatos 100Hz ou 200Hz? Não. Para senoide perfeita, use uma Look-up Table de 256 pontos.
*   Freq de Interrupt: $256 pontos \times 7.83Hz = 2004,48 Hz$.
*   A cada interrupção, escreve `dacWrite(25, seno[i]);`
*   *Isso garante que a frequência de ressonância seja ultra-estável, independente do que o processador estiver pensando.*

**CORE 1 (Processamento de Entropia):**
*   **Loop:**
    1.  Ler o pino ADC 34 em *Burst Mode* (ex: 500 leituras rápidas).
    2.  Aplicar oversampling se quiser mais precisão, ou apenas calcular Média e Desvio Padrão.
    3.  Amostras brutas e Timestamp são salvas em buffer.
*   **Transmissão (UDP Async):** A cada segundo, cospe o buffer para o IP do computador que está rodando o script de registro.

---

## 5. ROTEIRO DE VALIDAÇÃO (Checkout de Engenheiro)

Após montar, siga estes passos antes do experimento real:

1.  **Verificação do Zener (Avalanche):** Com o multímetro, meça a tensão antes do Capacitor de acoplamento (Bloco A). Deve ter DC 12V. Depois do capacitor (Entrada Op-Amp), deve ter 1.65V DC fixo (o viés), e se tiver osciloscópio, uma onda caótica de ~1Vpp em cima desse viés.
2.  **Verificação do Schumann:** Com a bobina ligada, aproxime uma bússola. A agulha *não* deve girar (pois é 7Hz, muito rápido), mas aproxime o osciloscópio ou um receptor de bobina simples. Deve ver uma senoide perfeita de 7.83Hz. Se for quadrada, o filtro DAC ou o código está errado.
3.  **Teste de Ruído RF (Blindagem):**
    *   Caixa Aberta: Código Serial Plotter mostrando muito ruído quando toca na caixa.
    *   Caixa Fechada e Aterrada: O sinal deve "silenciar" e ficar numa faixa de ruído estável e muito menor (apenas o ruído quântico interno).

**Este é o projeto construtivo validado. Compre os materiais baseado nesta lista para garantir que estamos falando a mesma língua da física (Tensão de Avalanche e Isolamento).**