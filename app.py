import streamlit as st

st.title("calculadora IMC 📱")
st.subheader("Feito com streamlit ❤️python ")

altura = st.number_input("Digite s sua altura", min_value = 0.0)
peso = st.number_input("Digite seu peso", min_value = 0.0)

if st.button("Calcular"):
    imc = peso / altura ** 2
    
    
    if imc < 18.5:
        st.image("https://i.pinimg.com/736x/e3/fa/a5/e3faa562d5d7fc9f9a7671ed475eb7ed.jpg")
        st.error("Abaixo do peso☠️")
 
    elif imc <= 24.9:
        st.image("https://i.pinimg.com/736x/f5/0f/8f/f50f8f5315aec6f7cf3094d3bc341836.jpg")
        st.error("Peso normal👌")

    elif imc <= 29.9: 
        st.image("https://th.bing.com/th/id/R.b000389614217e40c304c5df45d92545?rik=anScIAB%2bQNzSLA&riu=http%3a%2f%2fgetwallpapers.com%2fwallpaper%2ffull%2f9%2f2%2f9%2f1266532-widescreen-homer-simpson-wallpaper-hd-1892x2706.jpg&ehk=jNawIqiUUw%2bQp70kGVcDesCVgJbwmUFg2Lj5dauKHkI%3d&risl=&pid=ImgRaw&r=0")
        st.error("sobrepeso")
        
    elif imc <= 34.9:
        st.image("https://static1.purepeople.com.br/articles/5/37/73/45/@/4332053-jojo-todynho-adotou-habitos-de-vida-mais-580x0-4.jpg")
        st.error("obesidade I")

    elif imc <= 39.9:
        st.image("https://img.freepik.com/fotos-premium/fat-boy-estilo-de-personagem-de-desenho-animado-estilo-anime-papel-de-parede-gordo-modelo-de-fundo-renderizacao-de-personagem_916211-432982.jpg?w=2000")
        st.error("obesidade II")
        
    else:
        st.image("https://www.rbsdirect.com.br/filestore/6/7/9/5/7/2/5_8e00034ed9a365b/5275976_1250570ec9881b6.jpg?w=3840&format=webp")
        st.error("obesidade III")