import streamlit as st

st.title ("calcul de mon IMC")


poids = st.number_input("entrez mon poids")
taille = st.number_input("entrez ma taille")

                         
if st.button("calcul") :
    imc=poids//(taille)**2
    st.write(imc)

    if imc < 18.5:
        st.warning("la personne est maigre")
        
    elif 18.5<IMC<25:
        st.success("poids normal")

    elif 25<IMC<30:
        st.warning("surpoids")

    elif imc>=30:
        st.error("obese")

    else:
     st.info("ce n'est pas un nombre")
                         