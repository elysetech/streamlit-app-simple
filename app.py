import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

# Configuration de la page
st.set_page_config(
    page_title="Mon App Streamlit",
    page_icon="🚀",
    layout="wide"
)

# Titre principal
st.title("🚀 Mon Application Streamlit Simple")
st.markdown("---")

# Sidebar
st.sidebar.header("Navigation")
page = st.sidebar.selectbox(
    "Choisissez une page:",
    ["Accueil", "Données", "Graphiques", "Calculatrice"]
)

if page == "Accueil":
    st.header("Bienvenue dans mon application Streamlit!")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("À propos de cette app")
        st.write("""
        Cette application démontre les fonctionnalités de base de Streamlit :
        - Interface utilisateur interactive
        - Visualisation de données
        - Widgets interactifs
        - Mise en page responsive
        """)
        
        # Widget interactif
        nom = st.text_input("Entrez votre nom:")
        if nom:
            st.success(f"Bonjour {nom}! 👋")
    
    with col2:
        st.subheader("Informations")
        st.info(f"Date et heure actuelles: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
        
        # Slider
        age = st.slider("Votre âge:", 0, 100, 25)
        st.write(f"Vous avez {age} ans")

elif page == "Données":
    st.header("📊 Exploration de Données")
    
    # Génération de données d'exemple
    @st.cache_data
    def generate_data():
        np.random.seed(42)
        data = {
            'Nom': [f'Personne_{i}' for i in range(1, 101)],
            'Age': np.random.randint(18, 65, 100),
            'Salaire': np.random.randint(30000, 100000, 100),
            'Ville': np.random.choice(['Paris', 'Lyon', 'Marseille', 'Toulouse', 'Nice'], 100)
        }
        return pd.DataFrame(data)
    
    df = generate_data()
    
    st.subheader("Dataset d'exemple")
    st.dataframe(df)
    
    # Statistiques
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Nombre total", len(df))
    with col2:
        st.metric("Âge moyen", f"{df['Age'].mean():.1f}")
    with col3:
        st.metric("Salaire moyen", f"{df['Salaire'].mean():.0f}€")
    with col4:
        st.metric("Villes", df['Ville'].nunique())

elif page == "Graphiques":
    st.header("📈 Visualisations")
    
    # Génération de données pour les graphiques
    @st.cache_data
    def generate_chart_data():
        dates = pd.date_range('2023-01-01', periods=100, freq='D')
        values = np.cumsum(np.random.randn(100)) + 100
        return pd.DataFrame({'Date': dates, 'Valeur': values})
    
    chart_data = generate_chart_data()
    
    # Graphique linéaire
    st.subheader("Graphique linéaire")
    st.line_chart(chart_data.set_index('Date'))
    
    # Histogramme
    st.subheader("Histogramme")
    hist_data = np.random.normal(50, 15, 1000)
    fig, ax = plt.subplots()
    ax.hist(hist_data, bins=30, alpha=0.7, color='skyblue')
    ax.set_xlabel('Valeurs')
    ax.set_ylabel('Fréquence')
    ax.set_title('Distribution normale')
    st.pyplot(fig)
    
    # Graphique en barres
    st.subheader("Graphique en barres")
    categories = ['A', 'B', 'C', 'D', 'E']
    values = [23, 45, 56, 78, 32]
    
    fig, ax = plt.subplots()
    ax.bar(categories, values, color='lightcoral')
    ax.set_xlabel('Catégories')
    ax.set_ylabel('Valeurs')
    ax.set_title('Données par catégorie')
    st.pyplot(fig)

elif page == "Calculatrice":
    st.header("🧮 Calculatrice Simple")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Opérations de base")
        num1 = st.number_input("Premier nombre:", value=0.0)
        num2 = st.number_input("Deuxième nombre:", value=0.0)
        
        operation = st.selectbox(
            "Choisissez une opération:",
            ["Addition", "Soustraction", "Multiplication", "Division"]
        )
        
        if st.button("Calculer"):
            if operation == "Addition":
                result = num1 + num2
            elif operation == "Soustraction":
                result = num1 - num2
            elif operation == "Multiplication":
                result = num1 * num2
            elif operation == "Division":
                if num2 != 0:
                    result = num1 / num2
                else:
                    st.error("Division par zéro impossible!")
                    result = None
            
            if result is not None:
                st.success(f"Résultat: {result}")
    
    with col2:
        st.subheader("Convertisseur de température")
        temp = st.number_input("Température:", value=0.0)
        conversion = st.radio(
            "Conversion:",
            ["Celsius vers Fahrenheit", "Fahrenheit vers Celsius"]
        )
        
        if st.button("Convertir"):
            if conversion == "Celsius vers Fahrenheit":
                converted = (temp * 9/5) + 32
                st.info(f"{temp}°C = {converted:.2f}°F")
            else:
                converted = (temp - 32) * 5/9
                st.info(f"{temp}°F = {converted:.2f}°C")

# Footer
st.markdown("---")
st.markdown("*Application créée avec Streamlit* 🎈")
