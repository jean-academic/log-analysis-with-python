# 🔍 Log Analysis with Python

Este repositório demonstra, de forma prática, como realizar **leitura, tratamento e análise de logs**
utilizando **Python e Pandas**, adotando a **mentalidade de um Analista de Suporte / SOC**.

O foco não é apenas o código, mas o **processo de investigação**, interpretação de dados e tomada de decisão.

---

## 🎯 Objetivo

Simular um cenário real onde logs precisam ser analisados para identificar padrões suspeitos,
falhas recorrentes e possíveis incidentes de segurança.

---

## 📂 Estrutura do Projeto

- `data/` → logs de exemplo (CSV)
- `scripts/` → script de análise
- `reports/` → relatório gerado após a análise
- `README.md` → documentação do processo
- `requirements.txt` → dependências do projeto

---

## 📄 Formato dos Logs

Os logs estão em formato **CSV**, onde cada linha representa um evento.

Exemplo de campos:
- `timestamp`
- `user`
- `ip_address`
- `event_type`
- `status`

---

## 🧠 Metodologia de Análise

A análise segue o fluxo real de um analista:

1. Definição da hipótese (ex: falhas de login)
2. Filtragem de eventos relevantes
3. Análise individual de registros
4. Identificação de padrões e repetições
5. Interpretação contextual (usuário, IP, horário)
6. Geração de relatório
7. Proposta de ação

---

## 🐍 Script de Análise

O script utiliza **Pandas** para:

- Leitura de logs
- Limpeza de dados
- Filtragem por tipo de evento
- Contagem de ocorrências
- Identificação de padrões suspeitos

---

## 📊 Exemplo de Resultado

- IPs com múltiplas falhas de login
- Usuários com tentativas consecutivas
- Horários fora do expediente
- Eventos críticos priorizados

O resultado final é salvo em um relatório de texto.

---

## 🛠 Tecnologias Utilizadas

- Python 3
- Pandas

---

## 👤 Autor

Jean Carlo de Oliveira Filho  
🔗 GitHub: https://github.com/JeanCOF  
🔗 Portfólio: https://jeancarlofilhodev.vercel.app

---

## ⚠️ Observação

Este projeto é **educacional e demonstrativo**, simulando cenários comuns encontrados em ambientes
de suporte técnico, SOC e análise de sistemas.
