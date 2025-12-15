import pandas as pd        

#carregar os logs 

df = pd.read_csv("data/sample_logs.csv")

#Limpeza básica 

df.dropna(inplace=True)
df["event_type"] = df["event_type"].str.upper().str.strip()

#Filtrar falhas de login 

failed_logins = df[df["event_type"] == "LOGIN_FAILED"]

#Contar falhas por IP

ip_count = failed_logins["ip_address"].value_counts()

#Gerar relátorio 

with open("reports/analysis_report.txt", "w") as report:
    report.write("Relatório de Análise de logs\n")
    report.write("=======================================\n")
    report.write("IPs com falhas repetidas de login:\n\n")

    for ip, count in ip_count.items():
        report.write(f"{ip} - {count} tentativas\n")

print("Análise concluida. Relátorio gerado")
