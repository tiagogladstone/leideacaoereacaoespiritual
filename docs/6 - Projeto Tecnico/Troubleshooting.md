# 🛠️ Troubleshooting — Guia de Resolução de Problemas

Este documento consolida todos os problemas comuns e suas soluções para o projeto REG-Schumann V1.

---

## 🔌 Problemas de Energia

### ❌ O ESP32 não liga
| Causa Provável | Solução |
|----------------|---------|
| Bateria descarregada | Carregue via USB no TP4056 (LED vermelho = carregando, azul = cheio) |
| Chave gangorra desligada | Verifique a posição da chave |
| Curto-circuito na placa | Desconecte tudo e teste apenas ESP32 via USB |
| Cabo USB só de carga | Use um cabo que transfira dados |

### ❌ O MT3608 não chega em 12V
| Causa Provável | Solução |
|----------------|---------|
| Bateria fraca | Carregue a bateria primeiro |
| Trimpot no limite | Gire o parafuso dourado no sentido anti-horário |
| Módulo defeituoso | Teste com multímetro; se VIN=4V e VOUT<5V, troque o módulo |

---

## 📊 Problemas no Sensor (ADC)

### ❌ Leitura travada em 4095 (saturação alta)
| Causa Provável | Solução |
|----------------|---------|
| Ganho do Op-Amp alto demais | Gire o Trimpot para **diminuir** o ganho |
| Offset DC errado | Verifique o divisor de tensão (1.65V no pino 3 do MCP6002) |
| Op-Amp queimado | Troque o chip (por isso usamos soquete) |

### ❌ Leitura travada em 0 (saturação baixa)
| Causa Provável | Solução |
|----------------|---------|
| Transistor não entrou em avalanche | Aumente a tensão do MT3608 para 14V+ |
| Perna do BC547 soldada errada | Verifique: Emissor no +12V, Coletor no resistor |
| Capacitor de acoplamento com defeito | Substitua o 100nF cerâmico |

### ❌ Leitura fixa em ~2000 (sem ruído)
| Causa Provável | Solução |
|----------------|---------|
| Transistor não está em avalanche | Aumente tensão do MT3608 ou troque o BC547 (lotes variam) |
| Base do BC547 conectada | Corte ou deixe flutuando a perna do meio |
| Ganho muito baixo | Gire o Trimpot para **aumentar** o ganho |

### ❌ Ruído muito "comportado" (ondas regulares)
| Causa Provável | Solução |
|----------------|---------|
| Interferência de 60Hz da rede | Use bateria, não USB conectado à tomada |
| Gaiola de Faraday aberta | Feche a caixa de alumínio completamente |
| Caixa não aterrada | Conecte um fio do GND da placa na carcaça metálica |

---

## 📡 Problemas de Comunicação Wi-Fi/UDP

### ❌ ESP32 não conecta no Wi-Fi
| Causa Provável | Solução |
|----------------|---------|
| SSID ou senha errados | Verifique maiúsculas/minúsculas no código |
| Roteador longe | Aproxime ou use um repetidor |
| Wi-Fi 5GHz | ESP32 só suporta 2.4GHz |

### ❌ Servidor Python não recebe pacotes
| Causa Provável | Solução |
|----------------|---------|
| IP errado no código C++ | Use `ipconfig` (Windows) ou `ifconfig` (Mac/Linux) para descobrir o IP do PC |
| Firewall bloqueando | Libere a porta 4210 UDP no firewall |
| ESP32 não está no mesmo Wi-Fi | Verifique se ambos estão na mesma rede |

### ❌ Dados chegam corrompidos (valores estranhos)
| Causa Provável | Solução |
|----------------|---------|
| Buffer size errado | Verifique se o Python espera 500 bytes (250 × 2) |
| Pacotes perdidos | Reduza a taxa de envio no ESP32 |

---

## 🧲 Problemas na Bobina Schumann

### ❌ Bobina não gera campo magnético
| Causa Provável | Solução |
|----------------|---------|
| Fio esmaltado não raspado | Use estilete para remover o verniz das pontas antes de soldar |
| TIP122 queimado | Teste com multímetro; se Base-Emissor não conduz, troque |
| Diodo flyback invertido | A faixa cinza (catodo) deve estar no lado POSITIVO |

### ❌ Bobina esquenta muito
| Causa Provável | Solução |
|----------------|---------|
| Curto-circuito nas espiras | Verifique se o verniz não foi raspado no meio do fio |
| Resistência muito baixa | Use fio AWG 28 ou mais fino |

---

## 📈 Problemas na Análise de Dados

### ❌ Gráfico não aparece (matplotlib)
| Causa Provável | Solução |
|----------------|---------|
| Bibliotecas não instaladas | `pip install pandas matplotlib numpy` |
| Arquivo CSV não encontrado | Verifique o nome do arquivo no script |

### ❌ Nenhuma anomalia detectada (tudo dentro de 3σ)
| Causa Provável | Solução |
|----------------|---------|
| Isso pode ser o resultado correto! | Se não houve intenção, não deveria haver anomalia |
| Sensor não está funcionando | Verifique se os dados variam (não são constantes) |
| Janela de análise muito grande | Reduza `JANELA_MEDIA` no script para 20 ou 10 |

### ❌ Muitas anomalias falsas (tudo fora de 3σ)
| Causa Provável | Solução |
|----------------|---------|
| Gaiola de Faraday não está funcionando | Teste: aproxime celular ligando, se o gráfico pular, a blindagem falhou |
| Interferência de 60Hz | Desligue aparelhos próximos, use bateria |
| Baseline não foi capturado | Faça 1h de gravação em sala vazia primeiro |

---

## 🔐 Problemas com Hash Criptográfico

### ❌ Hash não bate na verificação
| Causa Provável | Solução |
|----------------|---------|
| Arquivo foi modificado | Mesmo 1 espaço ou quebra de linha muda o hash |
| Encoding diferente | Garanta que o arquivo é salvo em UTF-8 |

---

## 📞 Ainda com problemas?

1. Releia o documento específico da fase que está dando erro
2. Use o **Serial Monitor** do Arduino IDE para debug
3. Teste cada bloco isoladamente antes de integrar

---

*Última atualização: Dezembro 2024*
