"""
REG-Schumann V1 — Gerador de Prova de Intenção (Hash Criptográfico)
====================================================================
Cria um hash SHA-256 que prova que você declarou sua intenção
ANTES de ver os resultados do experimento.

Uso:
    python gerar_prova.py

Procedimento:
    1. Execute este script ANTES da sessão de intenção
    2. Publique APENAS o hash (Twitter, WhatsApp, OpenTimestamps)
    3. Depois do experimento, libere o arquivo original para verificação
"""

import hashlib
import datetime
import os

print("=" * 60)
print("  GERADOR DE PROVA DE INTENÇÃO (BLOCKCHAIN STYLE)")
print("=" * 60)
print()

# Coleta informações
print("Preencha os dados da sessão:\n")
data_sessao = input("Data da sessão (ex: 07/12/2024): ").strip()
horario_inicio = input("Horário de início (ex: 14:00): ").strip()
horario_fim = input("Horário de fim (ex: 14:30): ").strip()
operador = input("Nome do operador: ").strip()
objetivo = input("Objetivo/intenção da sessão: ").strip()

# Monta o conteúdo do arquivo
timestamp_geracao = datetime.datetime.now().isoformat()
conteudo_real = f"""=== REGISTRO DE INTENÇÃO ===
Gerado em: {timestamp_geracao}

DADOS DA SESSÃO:
- Data: {data_sessao}
- Horário: {horario_inicio} às {horario_fim}
- Operador: {operador}
- Objetivo: {objetivo}

Este arquivo prova que a intenção foi declarada ANTES do experimento.
O hash SHA-256 deste conteúdo foi publicado antes da análise dos dados.
"""

# Salva arquivo original (secreto até a revelação)
nome_arquivo = f"INTENCAO_{data_sessao.replace('/', '-')}_{horario_inicio.replace(':', 'h')}.txt"
with open(nome_arquivo, "w", encoding="utf-8") as f:
    f.write(conteudo_real)

# Gera o Hash SHA-256
hash_obj = hashlib.sha256(conteudo_real.encode('utf-8'))
hash_hex = hash_obj.hexdigest()

# Exibe resultado
print()
print("=" * 60)
print("  ARQUIVO GERADO COM SUCESSO!")
print("=" * 60)
print()
print(f"📄 Arquivo salvo: {nome_arquivo}")
print("   ⚠️  NÃO modifique este arquivo até a revelação!")
print()
print("-" * 60)
print("  HASH PARA PUBLICAÇÃO (copie e poste AGORA):")
print("-" * 60)
print()
print(f"    {hash_hex}")
print()
print("-" * 60)
print()
print("📌 PRÓXIMOS PASSOS:")
print("   1. Copie o hash acima")
print("   2. Poste em algum lugar público (Twitter, WhatsApp, Telegram)")
print("   3. Para máxima segurança, use OpenTimestamps.org")
print("   4. Realize a sessão de intenção no horário declarado")
print("   5. Após a análise, libere o arquivo .txt para verificação")
print()
print("🔐 Qualquer pessoa pode verificar: sha256sum", nome_arquivo)
print()
