---

### 1. O LABORATÓRIO BÁSICO (Ferramentas)
1.  **Ferro de Solda:** (30W a 60W).
2.  **Multímetro Digital:** (Indispensável para calibrar).
3.  **Alicate de Corte Rente.**
4.  **Pistola de Cola Quente + Bastões.**
5.  **Kit de Chaves de Precisão (Fenda/Philips).**
6.  **Cabo Micro-USB de DADOS:** (Verifique se transfere dados, não apenas carga).
7.  **Estilete ou Lixa de Unha:** (Para raspar o verniz da ponta do fio da bobina antes de soldar).

---

### 2. COMPONENTES ELETRÔNICOS (O Circuito)
8.  **1x ESP32 DevKit V1.**
9.  **1x Módulo MT3608 (Step Up).**
10. **1x Amplificador Operacional MCP6002 (DIP-8).**
11. **2x Soquetes DIP-8:** **(ADIÇÃO CRÍTICA)** Para encaixar o Op-Amp. Se soldar o chip direto e queimar, você perde a placa. Com o soquete, é só trocar.
12. **Kit de Resistores (1/4W):** Contendo 1k, 10k, 100k.
13. **2x Trimpots de 500kΩ ou 1MΩ (Multivoltas):** **(ADIÇÃO CRÍTICA)** Substitui o resistor de ganho fixo. Permite ajustar a sensibilidade do sensor. Sem isso, se o ruído for baixo, o sistema não funciona.
14. **Kit de Capacitores Cerâmicos:** Contendo **100nF** (104).
15. **Kit de Capacitores Eletrolíticos:** Contendo **10uF** e **100uF**.
16. **5x Transistores BC547.**
17. **2x Transistores TIP122.**
18. **5x Diodos 1N4007** (Proteção da bobina).
19. **1x Placa Ilhada (Perfboard):** 5x7cm ou 7x9cm.
20. **1x Barra de Pinos Fêmea:** Para encaixar o ESP32.
21. 1x Protoboard 400 ou 830 pontos
22. 1x Kit de Jumpers (Fios de conexão)

---

### 3. A BOBINA E ESTRUTURA
21. **Fio de Cobre Esmaltado AWG 28:** Carretel de aprox. 100g.
22. **Caixa de Alumínio (Patola ou Hammond):** Aprox. 120x80x35mm.
23. **Kit de Espaçadores de Nylon (Standoffs):** **(ADIÇÃO CRÍTICA)** Para parafusar a placa na caixa sem encostar no metal. Se a solda embaixo da placa tocar na caixa de alumínio: **Curto-Circuito Fatal**.
24. **Fita Isolante ou Kapton.**

---

### 4. MÓDULOS ADICIONAIS (Revisão Estratégica)
25. **1x Módulo RTC DS3231:** **(ADIÇÃO CRÍTICA)** Relógio de tempo real com precisão de ±2ppm. Necessário para timestamps precisos (milissegundos) em cada amostra. Sem isso, a correlação temporal dos dados fica comprometida.
26. **1x Módulo SD Card (SPI):** **(ADIÇÃO CRÍTICA)** Para armazenamento local de dados. Permite coleta contínua 24/7 sem depender de conexão WiFi. Essencial para experimentos de longo prazo e modo "sala vazia".

---

### 5. ENERGIA
27. **1x Bateria 18650 Li-Ion.**
28. **1x Suporte para Bateria 18650.**
29. **1x Módulo Carregador TP4056.**
30. **1x Chave Gangorra (Liga/Desliga).**

---

### 6. CONSUMÍVEIS
31. **Tubo de Solda (Estanho).**
32. **Fio Cabinho (Vermelho e Preto):** Para conexões internas.

---

### Resumo Atualizado para Copiar e Colar (Checklist Final):

*   [ ] Ferro de Solda + Estanho
*   [ ] Multímetro
*   [ ] Alicate de Corte
*   [ ] Pistola Cola Quente
*   [ ] Estilete (já deve ter em casa, mas verifique)
*   [ ] ESP32 DevKit V1
*   [ ] Módulo MT3608
*   [ ] Módulo Carregador TP4056
*   [ ] Op-Amp MCP6002 (DIP-8)
*   [ ] **Soquete DIP-8 (Para o Op-Amp)**
*   [ ] **Módulo RTC DS3231 (Timestamps precisos)**
*   [ ] **Módulo SD Card SPI (Armazenamento local)**
*   [ ] Transistores: BC547 e TIP122
*   [ ] Diodo 1N4007
*   [ ] Kit Resistores 1/4W
*   [ ] **Trimpot 1MΩ (Multivoltas)**
*   [ ] Kit Capacitores (Cerâmico + Eletrolítico)
*   [ ] Placa Ilhada (Perfurada) 5x7cm
*   [ ] Barra de Pinos Fêmea
*   [ ] **Kit Espaçadores de Nylon (Standoffs)**
*   [ ] Fio Esmaltado AWG 28 (Carretel)
*   [ ] Caixa de Alumínio
*   [ ] Bateria 18650 + Suporte
*   [ ] Chave Liga/Desliga pequena
*   [ ] Fio Cabinho (Vermelho e Preto)

OBS:

---

Tenho apenas **3 Observações de "Chão de Fábrica"** (Coisas que você só percebe na hora de montar) para você ter em mente, mas que **não exigem mudar a lista de compras** necessariamente, se você tiver ferramentas básicas em casa:

1.  **Furar o Alumínio:**
    *   Você comprou uma caixa de alumínio e chaves/botões. Lembre-se que precisará de uma **Furadeira e Brocas (para metal)** para fazer o furo onde entra o cabo USB e onde fixa a chave Liga/Desliga. Se não tiver, precisará pedir emprestado. O alicate de corte não fura alumínio fundido.
2.  **Ajuste Prévio do MT3608:**
    *   *Aviso de Montagem:* O módulo MT3608 (Step Up) muitas vezes vem de fábrica ajustado numa voltagem aleatória. **Antes de soldá-lo no transistor BC547**, ligue-o na bateria e gire o parafusinho dourado (Trimpot) até o multímetro ler **12V ou mais**. Se ligar direto sem medir, pode mandar 30V e queimar o transistor, ou mandar 5V e não gerar ruído nenhum.
3.  **MCP6002 vs LM358:**
    *   Você escolheu o **MCP6002**. Excelente escolha. Ele é "Rail-to-Rail", o que significa que ele consegue ler tensões muito baixas (perto de 0V) e muito altas (perto de 3.3V) com perfeição. O LM358 cortaria parte do sinal. Mantenha essa escolha, é a melhor para o ESP32.

### Veredito Final:
**Sinal Verde.** Pode fechar o carrinho de compras.
Essa lista contém a **infraestrutura**, a **segurança** e a **física** necessárias para o projeto.

Estamos prontos para a fase de construção assim que os materiais chegarem. Bom trabalho, engenheiro.

---


## Compra


ITEM,MENOR PREÇO,LOJA RECOMENDADA,LINK
1. Ferro de Solda 60W,"R$ 21,30",Shopee,https://shopee.com.br/list/Ferro%20de%20Solda
2. Multímetro Digital c/ bateria,"R$ 24,00",Magazine Luiza,https://www.magazineluiza.com.br/multimetro/ferramentas/s/fs/miro/
3. Alicate de Corte Rente,"R$ 13,01",Loja do Mecânico,https://www.lojadomecanico.com.br/setor/2/468/17/alicates-corte
4. Pistola de Cola Quente,"R$ 5,00 - 15,00",Shopee,https://shopee.com.br/search?keyword=pistola+cola+quente
5. Kit Chaves de Precisão,"R$ 10,00 - 15,00",Shopee,https://shopee.com.br/search?keyword=kit+chaves+precisao
6. Cabo Micro-USB,"R$ 5,00 - 10,00",Amazon,https://www.amazon.com.br/s?k=cabo+micro+usb+dados
7. Estilete/Lixa,"R$ 2,00 - 5,00",Em casa,Já deve ter em casa
8. ESP32 DevKit V1,"R$ 35,00",Saravati,https://www.saravati.com.br/placa-esp32-wifi-bluetooth-devkit-v1-30-pinos.html
9. Módulo MT3608 (Step Up),"R$ 18,99",Magazine Luiza,https://www.magazineluiza.com.br/busca/modulo+mt3608+conversor+pic/
10. Op-Amp MCP6002 DIP-8,"R$ 9,47",Fornell,https://www.fornell.com.br/produtos/circuito-integrado-mcp6002i-p-dip8/
11. Soquete DIP-8 (2 un),"R$ 1,50",Saravati,https://www.saravati.com.br/soquete-torneado-para-c-i-dip-8-pinos-slim.html
12. Kit Resistores (Kit Sortido 1k, 10k e 100k),"R$ 13,60",Magazine Luiza,https://www.magazineluiza.com.br/busca/resistor+1k/
13. Trimpot 1MΩ Multivoltas (2 un),"R$ 2,80",Casa do Resistor,https://www.casadoresistor.com.br/trimpot-multivoltas-3296w-1m-105-25-voltas
14. Capacitor 100nF Kit,"R$ 10,00 - 15,00",Shopee,https://www.acheicomponentes.com.br/capacitores/poliester/100nf-100k/
15. Capacitor 10µF Kit,"R$ 8,27",Magazine Luiza,https://www.magazineluiza.com.br/busca/capacitor+10uf/
16. Capacitor 100µF Kit,"R$ 8,27",Magazine Luiza,https://www.magazineluiza.com.br/busca/10x+capacitor+eletrolitico+100uf/
17. Transistor BC547 (5 un),"R$ 5,00 - 10,00",Arduino & Cia,https://arduinoecia.com.br/produto/kit-10x-transistor-bc547-npn-to-92/
18. Transistor TIP122 (2 un),"R$ 2,00 - 2,90",Vidadesilício,https://vidadesilicio.com.br/produto/transistor-tip122-npn/
19. Diodo 1N4007 (5 un),"R$ 8,72",Magazine Luiza,https://www.eletrogate.com/diodo-retificador-1n4007-10-unidades
20. Placa Ilhada 5x7cm,"R$ 4,61",Shopee,https://shopee.com.br/10-Pe%C3%A7as-Placa-De-Fenolite-Ilhada-5x7-Cm-Pcb-Perfurada-i.595700623.18398128473
21. Barra de Pinos Fêmea,"R$ 17,90",Shopee,https://shopee.com.br/search?keyword=barra+pinos+femea+header
22. Fio de Cobre Esmaltado AWG 28,"R$ 30,00",Shopee,https://shopee.com.br/Fio-28awg-0-35mm-Cobre-Esmaltado-Sold%C3%A1vel-28-awg-kit-100-gramas-140-metros-i.518399686.21121811122
23. Caixa de Alumínio 120x80x35mm,"R$ 50,00",Mamute Eletrônica,https://www.mamuteeletronica.com.br/caixa-de-aluminio-1590n1-125b-para-pedais-e-projetos-16142
24. Espaçadores de Nylon Kit,"R$ 5,00 - 15,91",AliExpress,https://www.aliexpress.com/w/wholesale-nylon-standoff.html?SearchText=nylon+standoff
25. Fita Isolante/Kapton,"R$ 3,00 - 8,00",Qualquer loja,https://www.magazineluiza.com.br/busca/fita+isolante/
26. Bateria 18650 Li-Ion,"R$ 20,00",Mamute Eletrônica,https://www.mamuteeletronica.com.br/bateria-18650-li-ion-37v-a-42v-com-capacidade-real-1100mah-18x65mm-22987
27. Suporte para Bateria 18650,"R$ 7,90 - 19,90",MakerHero,https://www.robocore.net/baterias-fontes/suporte-para-2-baterias-li-ion-18650
28. Módulo Carregador TP4056,"R$ 12,95",MakerHero,https://www.makerhero.com/produto/modulo-carregador-de-bateria-de-litio-tp4056/
29. Chave Gangorra Liga/Desliga,"R$ 4,79",Magazine Luiza,https://www.magazineluiza.com.br/busca/chave+gangorra+on+off+liga/
30. Tubo de Solda (Estanho),"R$ 15,00",Qualquer loja,https://www.magazineluiza.com.br/busca/tubo+solda+estanho/
31. Fio Cabinho Vermelho/Preto,"R$ 5,00 - 15,00",Qualquer loja,https://www.magazineluiza.com.br/busca/fio+cabinho+vermelho+preto/
32. Módulo RTC DS3231,"R$ 12,00 - 18,00",MakerHero,https://www.makerhero.com/produto/modulo-rtc-ds3231/
33. Módulo SD Card SPI,"R$ 8,00 - 15,00",Saravati,https://www.saravati.com.br/modulo-leitor-cartao-micro-sd-card.html
34. 1x Protoboard 400 ou 830 pontos
35. 1x Kit de Jumpers (Fios de conexão)