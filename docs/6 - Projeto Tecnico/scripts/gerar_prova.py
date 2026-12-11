#!/usr/bin/env python3
# AVISO (11/dez/2026): substituído pela skill /selar (.claude/skills/selar/), que
# acrescenta o nonce (este script não tem, e o conteúdo dele é adivinhável), o log
# encadeado e o OpenTimestamps, e sela também o plano de análise. Mantido só como
# registro histórico. Ver _analise/02 - Plano Mestre.md §8.3 e a T-024 do backlog.
"""
═══════════════════════════════════════════════════════════════════════════════
GERADOR DE PROVA DE INTENÇÃO T.R.I. v2.0
Teoria da Ressonância Intencional - Validação Criptográfica

Cria um hash SHA-256 que prova matematicamente que você declarou sua intenção
ANTES de ver os resultados do experimento (protocolo duplo-cego).
═══════════════════════════════════════════════════════════════════════════════

Uso:
    python gerar_prova.py

Procedimento:
    1. Execute este script ANTES da sessão de intenção
    2. Publique APENAS o hash (Twitter, WhatsApp, OpenTimestamps)
    3. Depois do experimento, libere o arquivo original para verificação
"""

import hashlib
import datetime
import json
import os

print("╔═══════════════════════════════════════════════════════════════╗")
print("║       GERADOR DE PROVA DE INTENÇÃO T.R.I. v2.0                ║")
print("║            Validação Criptográfica SHA-256                    ║")
print("╚═══════════════════════════════════════════════════════════════╝")
print()

# Coleta informações
print("Preencha os dados da sessão:\n")
operador = input("Nome do operador: ").strip()
intencao = input("Tipo de intenção (HI/LO/BL): ").strip().upper()
descricao = input("Descrição da intenção (objetivo): ").strip()
data_sessao = input("Data da sessão (ex: 22/01/2026): ").strip()
horario_inicio = input("Horário de início (ex: 14:00): ").strip()
duracao = input("Duração planejada (minutos): ").strip()
schumann = input("Schumann ativo? (S/N): ").strip().upper()
notas = input("Notas adicionais (opcional): ").strip()

# Monta o conteúdo estruturado (JSON)
timestamp_geracao = datetime.datetime.now().isoformat()
conteudo = {
    "versao": "T.R.I. v2.0",
    "timestamp_geracao": timestamp_geracao,
    "operador": operador,
    "intencao": intencao,
    "descricao": descricao,
    "data_sessao": data_sessao,
    "horario_inicio": horario_inicio,
    "duracao_minutos": duracao,
    "schumann": "ON" if schumann == "S" else "OFF",
    "notas": notas
}

conteudo_str = json.dumps(conteudo, indent=2, ensure_ascii=False)

# Salva arquivo original (secreto até a revelação)
nome_arquivo = f"INTENCAO_{timestamp_geracao.replace(':','-').replace('.','-')}.json"
with open(nome_arquivo, "w", encoding="utf-8") as f:
    f.write(conteudo_str)

# Gera o Hash SHA-256
hash_obj = hashlib.sha256(conteudo_str.encode('utf-8'))
hash_hex = hash_obj.hexdigest()

# Exibe resultado
print()
print("═"*64)
print("              PROVA GERADA COM SUCESSO!")
print("═"*64)
print()
print(f"📄 Arquivo salvo: {nome_arquivo}")
print("   ⚠️  NÃO modifique este arquivo até a revelação!")
print()
print("─"*64)
print("  HASH SHA-256 PARA PUBLICAÇÃO (copie e poste AGORA):")
print("─"*64)
print()
print(f"  {hash_hex}")
print()
print("─"*64)
print()
print("📌 PROTOCOLO DE USO:")
print()
print("   ANTES DO EXPERIMENTO:")
print("   1. Copie o hash acima")
print("   2. Poste em local público com timestamp:")
print("      - Twitter/X")
print("      - WhatsApp (grupo)")
print("      - OpenTimestamps.org (máxima segurança)")
print()
print("   DURANTE O EXPERIMENTO:")
print("   3. Execute a sessão conforme declarado")
print("   4. Use comando correspondente no ESP32 (HI/LO/BL)")
print()
print("   APÓS O EXPERIMENTO:")
print("   5. Analise os dados com analise_dados.py")
print("   6. Publique o arquivo .json original")
print("   7. Qualquer pessoa pode verificar:")
print(f"      $ sha256sum {nome_arquivo}")
print()
print("═"*64)
print("  Este hash prova matematicamente que a intenção existia")
print("  ANTES do experimento, sem revelar seu conteúdo.")
print("═"*64)
print()
