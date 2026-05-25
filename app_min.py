import streamlit as st
from pricing_min import compute_cart_price

# Configuration minimaliste de la page
st.set_page_config(page_title="Ekinox Minimal", layout="centered")

st.title("🛒 Panier Ekinox : Back to the Future")
st.markdown("Entrez vos films (un par ligne). La saga *Back to the Future* bénéficie automatiquement de la promotion.")

# Entrée textuelle
raw_input = st.text_area(
    "Liste des films",
    value="Back to the Future 1\nBack to the Future 2\nBack to the Future 3\nLa chèvre",
    height=200
)

# Calcul et affichage
if st.button("Calculer le total", type="primary"):
    # Séparation par saut de ligne
    lines_list = raw_input.split("\n")
    
    # Appel de la logique métier
    invoice = compute_cart_price(lines_list)
    
    st.markdown("---")
    st.markdown("### Résultat")
    
    # Affichage du total avec un style basique
    st.markdown(
        f"""
        <div style="background-color: #0A0F1D; border: 1px solid #A997FF; border-radius: 10px; padding: 20px; color: white;">
            <h1 style="margin: 0; text-align: center; color: #A997FF;">{invoice["total_price"]:.2f} €</h1>
        </div>
        """, 
        unsafe_allow_html=True
    )
    
    # Affichage conditionnel de la remise
    if invoice["discount_amount"] > 0:
        st.success(f"Une économie de **{invoice['discount_amount']:.2f} €** a été appliquée sur les films de la saga !")