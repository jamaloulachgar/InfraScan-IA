import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Charger les données
df = pd.read_csv('debit_depart_R1_debit_In_1_IN_2_anomalies.csv', parse_dates=['formatted_timestamp'])

st.title("Dashboard de détection de fuites d'eau")

# Statistiques globales
st.subheader("Statistiques globales")
st.write(f"Nombre total de mesures : {len(df)}")
st.write(f"Nombre d'anomalies détectées : {(df['anomaly'] == -1).sum()}")

# Courbe des anomalies dans le temps
st.subheader("Anomalies dans le temps")
fig, ax = plt.subplots(figsize=(12, 4))
ax.plot(df['formatted_timestamp'], df['value'], label='Débit')
ax.scatter(df[df['anomaly'] == -1]['formatted_timestamp'], df[df['anomaly'] == -1]['value'], color='red', label='Anomalies')
ax.set_xlabel('Date')
ax.set_ylabel('Débit')
ax.legend()
st.pyplot(fig)



# 🔍 Proportion d’anomalies par mois
st.subheader("Proportion d'anomalies par mois")
df['mois'] = df['formatted_timestamp'].dt.to_period('M')  # déjà ajouté plus haut mais redondant ok
proportion_anomalies = df.groupby('mois')['anomaly'].apply(lambda x: (x == -1).mean())

# Afficher avec matplotlib
fig3, ax3 = plt.subplots(figsize=(12, 4))
proportion_anomalies.plot(kind='bar', ax=ax3, color='orange')
ax3.set_title("Proportion d'anomalies par mois")
ax3.set_ylabel("Proportion")
st.pyplot(fig3)
import matplotlib.pyplot as plt

# Filtrage des données entre avril et juin 2023
start_date = '2023-04-01'
end_date = '2023-06-30'
df_filtered = df_debit[(df_debit['formatted_timestamp'] >= start_date) & 
                       (df_debit['formatted_timestamp'] <= end_date)]

# Visualisation des séries temporelles filtrées
plt.figure(figsize=(15, 5))
for equip_id in capteurs_debit:
    temp_df = df_filtered[df_filtered['equipement_id'] == equip_id]
    plt.plot(temp_df['formatted_timestamp'], temp_df['value'], label=equip_id)
plt.title("Séries temporelles des capteurs de débit (avril à juin 2023)")
plt.xlabel("Date")
plt.ylabel("Débit (L/s)")
plt.legend()
plt.grid(True)
plt.show()


# Probabilité de fuite future
if 'proba_fuite' in df.columns:
    st.subheader("Probabilité de fuite future dans le temps")
    fig2, ax2 = plt.subplots(figsize=(12, 4))
    ax2.plot(df['formatted_timestamp'], df['proba_fuite'], label='Probabilité de fuite')
    ax2.axhline(y=0.7, color='red', linestyle='--', label='Seuil de risque (0.7)')
    ax2.legend()
    st.pyplot(fig2)
