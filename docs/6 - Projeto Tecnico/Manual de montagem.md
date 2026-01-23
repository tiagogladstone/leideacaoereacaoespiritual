Você tem total razão. Conversamos muito sobre *teoria*, *componentes* e *código*, mas ainda não documentamos o **"Como Montar"** (O Mapa da Mina).

Sem um diagrama passo-a-passo, você teria peças na mesa e dúvida de onde soldar o quê.

Aqui está o **MANUAL DE MONTAGEM: PROJETO REG-SCHUMANN V1**.
Imprima ou salve este guia. Ele segue a ordem lógica para você não queimar nada.

---

# MANUAL DE BANCADA: MONTAGEM PASSO-A-PASSO

**DICA DE OURO:** Não solde nada direto na placa final ainda. Se puder, faça um teste na protoboard antes. Se não tiver protoboard e for direto para a solda, siga a ordem exata abaixo.

---

## FASE 1: PREPARAÇÃO DA ENERGIA (A Base)
*Objetivo: Ter voltagens estáveis antes de conectar peças sensíveis.*

1.  **Soldar a Bateria:** Solde os fios do **Suporte de Bateria** na entrada `IN+` e `IN-` do módulo **TP4056**.
    *   *Nota:* O TP4056 será sua porta de carga USB.
2.  **A Chave Liga/Desliga:** Pegue a saída `OUT+` do TP4056. Solde um fio indo para a **Chave Gangorra**. A outra perna da chave sai para alimentar o sistema. (O negativo `OUT-` vai direto para o sistema).
3.  **Configurar o MT3608 (Passo Crítico):**
    *   Ligue a bateria e a chave. Conecte o `VIN+` e `VIN-` do **MT3608** nos fios que saem da bateria/chave.
    *   **Pegue o Multímetro.** Coloque na saída do MT3608.
    *   Gire o minúsculo parafuso dourado no topo do MT3608 (sentido anti-horário geralmente aumenta) até o multímetro ler **12.5V a 14V**.
    *   *Só depois de calibrar para 12V você segue adiante.*

---

## FASE 2: O SENSOR DE RUÍDO (A "Alma" Quântica)
*Componentes: Transistor BC547, Módulo MT3608 (já calibrado), Op-Amp e passivos.*

**Layout na Placa Ilhada:**
1.  **A Junção Reversa (O Gerador de Caos):**
    *   Pegue um **BC547**. Corte a perna do meio (Base).
    *   Solde a perna **EMISSOR** na linha de **+12V** (vinda do MT3608). *Sim, invertido.*
    *   Solde a perna **COLETOR** num resistor de **10kΩ**.
    *   Solde o outro lado do resistor no **GND** (Negativo da bateria).
    *   *O ponto onde o Coletor encontra o Resistor é sua Saída de Sinal.*

2.  **O Acoplamento:**
    *   Solde o **Capacitor 100nF** na saída do sinal (perna do Coletor).
    *   A outra perna do capacitor vai para o próximo estágio (Op-Amp).

---

## FASE 3: O AMPLIFICADOR (Condicionamento)
*Componentes: Soquete DIP-8, Resistores, Trimpot.*

**Preparando o Chip (Use o Soquete!):**
Não solde o chip MCP6002 direto. Solde o **Soquete DIP-8**. O MCP6002 tem essa pinagem:
```
   [ MCP6002 - Vista de Cima ]
   1: Saída A      --|U|--  8: VCC (3.3V)
   2: Inversora A  -------  7: Saída B
   3: Não-Inv A    -------  6: Inversora B
   4: GND          -------  5: Não-Inv B
```
Usaremos apenas o Lado A (Pinos 1, 2, 3).

1.  **Alimentação do Chip:**
    *   Pino 8 -> Conectar no pino **3V3** do ESP32. (**CUIDADO:** Não ligue no 12V, ou você queima o ESP32 depois).
    *   Pino 4 -> GND.

2.  **Criar o "Zero Virtual" (1.65V):**
    *   Faça um divisor: Dois resistores de 10kΩ. Um ligado no 3.3V, outro no GND. O meio deles tem 1.65V.
    *   Ligue esse "meio" no **Pino 3** (Entrada Não-Inversora).
    *   *E mais:* A perna solta do capacitor de 100nF (da FASE 2) *também* entra aqui no Pino 3.

3.  **Ganho Ajustável (O Trimpot):**
    *   Pegue o **Trimpot de 500k ou 1M**. Ele tem 3 pernas.
    *   Ligue a Perna 1 (qualquer ponta) no **Pino 1** (Saída).
    *   Ligue a Perna 2 (meio) no **Pino 2** (Entrada Inversora).
    *   Ligue um **Resistor de 1kΩ** entre o Pino 2 e o GND.

4.  **Saída Final:**
    *   Puxe um fio do **Pino 1** do soquete para o pino **D34** (GPIO 34) do ESP32.

---

## FASE 4: A BOBINA SCHUMANN (O Transmissor)
*Componentes: Transistor TIP122, Bobina, Diodo.*

1.  **Preparar a Bobina:**
    *   Raspe o verniz das duas pontas do fio da bobina.
2.  **O Driver de Força:**
    *   **Base do TIP122:** Solde um resistor de 1kΩ. O outro lado vai no **Pino D25** do ESP32.
    *   **Emissor do TIP122:** Solde no GND.
    *   **Coletor do TIP122:** Solde numa ponta da Bobina.
3.  **A Outra Ponta da Bobina:**
    *   Ligue no fio que vem do interruptor (**Pode ser o Vin/Bat** - Voltagem da bateria direta, aprox 4V. Não precisa passar pelo MT3608).
4.  **Proteção (Flyback Diode):**
    *   Solde o diodo 1N4007 em paralelo com a bobina (Pernas do diodo nas duas pontas da bobina).
    *   **Atenção:** A faixa cinza do diodo (Catodo) deve ficar do lado do FIO POSITIVO (Bateria).

---

## FASE 5: MONTAGEM NA CAIXA (Engenharia Mecânica)

1.  **O Sanduíche no Fundo da Caixa:**
    *   Camada de Fita Isolante no alumínio.
    *   Bobina Enrolada (Coloque-a no fundo).
    *   Outra camada grossa de isolamento (papelão, EVA ou plástico).
2.  **Fixação da Placa:**
    *   Cole os **Espaçadores de Nylon** na sua placa montada.
    *   Cole ou parafuse os espaçadores sobre o isolamento da bobina.
    *   *Regra de Ouro:* Nenhuma parte de metal da solda pode tocar a caixa ou a bobina.
3.  **Blindagem e Aterramento:**
    *   Solde um fio preto extra no **GND** da placa.
    *   Aparafuse ou prenda esse fio firmemente na **Carcaça de Alumínio** da caixa. Isso transforma a caixa numa extensão do terra, engolindo interferências externas.

---

## FASE 6: O PRIMEIRO TESTE (Calibração do Trimpot)
*Agora que está tudo montado, não feche a caixa ainda.*

1.  Encaixe o ESP32 e o Op-Amp nos soquetes.
2.  Conecte o ESP32 via USB no PC.
3.  Abra a Arduino IDE e carregue este **Sketch de Calibração** simples:
    ```cpp
    void setup() { Serial.begin(115200); }
    void loop() {
      Serial.println(analogRead(34)); // Lê o sensor
      delay(10);
    }
    ```
4.  Abra o **Serial Plotter** (CTRL+SHIFT+L).
5.  Ligue a chave da bateria do seu aparelho.
6.  **A AÇÃO:**
    *   Você verá uma linha na tela.
    *   Pegue a chave de fenda pequena.
    *   Gire o **Trimpot** lentamente.
    *   **Objetivo:** Faça a linha virar uma onda caótica que ocupa boa parte da tela, oscilando ao redor do valor 2000 (meio).
    *   Se estiver linha reta no topo (4095) -> Abaixe o ganho.
    *   Se estiver linha reta no fundo ou meio (0 ou 1800 fixo) -> Aumente o ganho.

Quando você vir o "Ruído Branco" dançando na tela, parabéns: **Sua máquina de capturar intenção está viva.**

Pode fechar a caixa e iniciar os softwares que programamos anteriormente.