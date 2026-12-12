#!/usr/bin/env python3
# APOSENTADO (T-066): fabrica significancia (bug df_cond.index // TRIAL_SIZE) / NAO USAR.
# Substituido pelo analisador novo (T-063). Mantido so como registro historico; o codigo abaixo nao foi alterado.
"""
═══════════════════════════════════════════════════════════════════════════════
SERVIDOR REG T.R.I. v2.0
Teoria da Ressonância Intencional - Receptor UDP

Recebe dados do ESP32 via UDP, salva em CSV e exibe análise em tempo real.
═══════════════════════════════════════════════════════════════════════════════

Uso:
    python reg_server.py

Requisitos:
    pip install numpy (opcional, para estatísticas avançadas)
"""

import socket
import struct
import datetime
import csv
import sys
import os
from collections import deque

# === CONFIGURAÇÃO ===
UDP_IP = "0.0.0.0"  # Escuta de qualquer IP na rede local
UDP_PORT = 4210
FILENAME = f"REG_DATA_{datetime.datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.csv"
TRIAL_SIZE = 200  # Bits por trial (padrão PEAR)
SIGMA_TRIAL = 7.07  # Desvio padrão esperado (√50)

# Tenta importar numpy para estatísticas
try:
    import numpy as np
    HAS_NUMPY = True
except ImportError:
    HAS_NUMPY = False

print("╔═══════════════════════════════════════════════════════════════╗")
print("║              SERVIDOR REG T.R.I. v2.0                         ║")
print("╚═══════════════════════════════════════════════════════════════╝")
print(f"\nGravando em: {FILENAME}")
print(f"Escutando porta: {UDP_PORT}")
print("Pressione CTRL+C para encerrar.\n")
print("─"*60)

# Buffer para cálculo de trials
bit_buffer = deque(maxlen=TRIAL_SIZE)
trial_count = 0
trial_sums = []

# Prepara arquivo CSV
with open(FILENAME, mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["Timestamp_Host", "Valor_Bruto", "Bit"])

    # Abre Socket UDP
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind((UDP_IP, UDP_PORT))

    try:
        packet_count = 0
        total_samples = 0
        
        while True:
            # Recebe pacote binário
            data, addr = sock.recvfrom(1024)

            # Hora exata da chegada (Host time)
            t_now = datetime.datetime.now().isoformat()

            # Desempacota os dados binários do C++ (Little Endian, unsigned short)
            count = len(data) // 2
            valores = struct.unpack(f'<{count}H', data)

            # Converte para bits e salva
            rows = []
            for v in valores:
                bit = 1 if v >= 2048 else 0
                rows.append([t_now, v, bit])
                bit_buffer.append(bit)
                total_samples += 1
                
                # Verifica se completou um trial (200 bits)
                if len(bit_buffer) == TRIAL_SIZE:
                    trial_count += 1
                    soma = sum(bit_buffer)
                    trial_sums.append(soma)
                    z_score = (soma - 100) / SIGMA_TRIAL
                    
                    # Calcula média geral
                    if HAS_NUMPY:
                        media_geral = np.mean(trial_sums)
                    else:
                        media_geral = sum(trial_sums) / len(trial_sums)
                    
                    # Exibe resultado do trial
                    indicador = ""
                    if abs(z_score) > 2:
                        indicador = " ⚡"
                    elif abs(z_score) > 1.5:
                        indicador = " •"
                    
                    print(f"[TRIAL #{trial_count:5d}] Soma: {soma:3d} | Z: {z_score:+.2f}σ | "
                          f"Média: {media_geral:.2f}{indicador}")
                    
                    bit_buffer.clear()

            writer.writerows(rows)
            packet_count += 1

            # Check de ERRO DE HARDWARE (a cada 50 pacotes)
            if packet_count % 50 == 0:
                avg = sum(valores) / len(valores)
                if avg == 0 or avg > 4090:
                    print(f"\n⚠️  [ALERTA] Sinal Saturado! Média={avg:.0f}")
                    print("    Verifique: ganho do Op-Amp, tensão MT3608, conexões.\n")

    except KeyboardInterrupt:
        print("\n")
        print("═"*60)
        print("              RESUMO DA SESSÃO")
        print("═"*60)
        print(f"Pacotes recebidos:   {packet_count:,}")
        print(f"Total de amostras:   {total_samples:,}")
        print(f"Trials completados:  {trial_count:,}")
        
        if trial_sums:
            if HAS_NUMPY:
                media = np.mean(trial_sums)
                std = np.std(trial_sums)
                z_global = (media - 100) / (SIGMA_TRIAL / np.sqrt(len(trial_sums)))
            else:
                media = sum(trial_sums) / len(trial_sums)
                variance = sum((x - media) ** 2 for x in trial_sums) / len(trial_sums)
                std = variance ** 0.5
                z_global = (media - 100) / (SIGMA_TRIAL / (len(trial_sums) ** 0.5))
            
            print(f"\nMédia das somas:     {media:.4f} (esperado: 100)")
            print(f"Desvio padrão:       {std:.4f} (esperado: ~7.07)")
            print(f"Z-score global:      {z_global:+.4f}")
            
            if abs(z_global) > 2.576:
                print("\n*** RESULTADO ALTAMENTE SIGNIFICATIVO (p < 0.01) ***")
            elif abs(z_global) > 1.96:
                print("\n** RESULTADO SIGNIFICATIVO (p < 0.05) **")
            elif abs(z_global) > 1.645:
                print("\n* RESULTADO MARGINALMENTE SIGNIFICATIVO (p < 0.10) *")
        
        print(f"\nDados salvos em: {FILENAME}")
        print("═"*60)
        sock.close()
