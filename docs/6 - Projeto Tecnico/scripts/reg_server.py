"""
REG-Schumann V1 — Servidor de Captura UDP
==========================================
Este script recebe os dados do ESP32 via UDP e salva em CSV.

Uso:
    python reg_server.py

Requisitos:
    Nenhuma biblioteca externa (usa apenas stdlib)
"""

import socket
import struct
import datetime
import csv
import sys
import os

# === CONFIGURAÇÃO ===
UDP_IP = "0.0.0.0"  # Escuta de qualquer IP na rede local
UDP_PORT = 4210
FILENAME = f"REG_DATA_{datetime.datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.csv"

# Buffer (Tamanho que o Arduino envia: 250 ints de 2 bytes = 500 bytes)
PACKET_SIZE = 500

print(f"--- SERVIDOR REG INICIADO ---")
print(f"Gravando em: {FILENAME}")
print(f"Escutando porta: {UDP_PORT}")
print("Pressione CTRL+C para encerrar.\n")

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
            data, addr = sock.recvfrom(1024)  # Buffer um pouco maior por segurança

            # Hora exata da chegada (Host time)
            t_now = datetime.datetime.now().isoformat()

            # Desempacota os dados binários do C++ (Little Endian, unsigned short)
            count = len(data) // 2
            valores = struct.unpack(f'<{count}H', data)

            # Salva no disco
            rows = [[t_now, v] for v in valores]
            writer.writerows(rows)

            # Telemetria Visual (a cada 10 pacotes)
            packet_count += 1
            if packet_count % 10 == 0:
                avg = sum(valores) / len(valores)
                print(f"pct#{packet_count} | Src: {addr[0]} | Média: {avg:.1f} | Último: {valores[-1]}", end='\r')

                # Check de ERRO DE HARDWARE
                if avg == 0 or avg > 4090:
                    print(f"\n[ALERTA] Sinal Saturado! Verifique ganho do Op-Amp ou cabo solto.")

    except KeyboardInterrupt:
        print("\n\nEncerrando captura.")
        print(f"Dados salvos em: {FILENAME}")
        sock.close()
