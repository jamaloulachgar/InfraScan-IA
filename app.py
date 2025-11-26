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
ax.scatter(df[df['anomaly'] == -1]['formatted_timestamp'], 
          df[df['anomaly'] == -1]['value'], color='red', label='Anomalies')
ax.set_xlabel('Date')
ax.set_ylabel('Débit')
ax.legend()
st.pyplot(fig)

# Proportion d’anomalies par mois
st.subheader("Proportion d'anomalies par mois")
df['mois'] = df['formatted_timestamp'].dt.to_period('M')
proportion_anomalies = df.groupby('mois')['anomaly'].apply(lambda x: (x == -1).mean())

# Afficher avec matplotlib
fig3, ax3 = plt.subplots(figsize=(12, 4))
proportion_anomalies.plot(kind='bar', ax=ax3, color='orange')
ax3.set_title("Proportion d'anomalies par mois")
ax3.set_ylabel("Proportion")
st.pyplot(fig3)

# Filtrage des données entre avril et juin 2023
st.subheader("Séries temporelles des capteurs de débit (avril à juin 2023)")
start_date = '2023-04-01'
end_date = '2023-06-30'
df_filtered = df[(df['formatted_timestamp'] >= start_date) & 
                 (df['formatted_timestamp'] <= end_date)]

# Vérifier si la colonne 'equipement_id' existe pour la visualisation par capteur
if 'equipement_id' in df.columns:
    capteurs_debit = df['equipement_id'].unique()
    fig4, ax4 = plt.subplots(figsize=(15, 5))
    for equip_id in capteurs_debit:
        temp_df = df_filtered[df_filtered['equipement_id'] == equip_id]
        ax4.plot(temp_df['formatted_timestamp'], temp_df['value'], label=equip_id)
    ax4.set_title("Séries temporelles des capteurs de débit (avril à juin 2023)")
    ax4.set_xlabel("Date")
    ax4.set_ylabel("Débit (L/s)")
    ax4.legend()
    ax4.grid(True)
    st.pyplot(fig4)
else:
    st.warning("La colonne 'equipement_id' n'est pas présente dans les données. Affichage d'une série temporelle unique.")
    fig4, ax4 = plt.subplots(figsize=(15, 5))
    ax4.plot(df_filtered['formatted_timestamp'], df_filtered['value'], label='Débit')
    ax4.set_title("Série temporelle du débit (avril à juin 2023)")
    ax4.set_xlabel("Date")
    ax4.set_ylabel("Débit (L/s)")
    ax4.legend()
    ax4.grid(True)
    st.pyplot(fig4)

# Probabilité de fuite future
if 'proba_fuite' in df.columns:
    st.subheader("Probabilité de fuite future dans le temps")
    fig2, ax2 = plt.subplots(figsize=(12, 4))
    ax2.plot(df['formatted_timestamp'], df['proba_fuite'], label='Probabilité de fuite')
    ax2.axhline(y=0.7, color='red', linestyle='--', label='Seuil de risque (0.7)')
    ax2.set_xlabel('Date')
    ax2.set_ylabel('Probabilité')
    ax2.legend()
    st.pyplot(fig2)
else:
    st.warning("La colonne 'proba_fuite' n'est pas présente dans les données.")