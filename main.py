def get_response(user_input):
    user_input = user_input.lower()

    if "preço" in user_input:
        return "💰 Nossos serviços variam conforme a necessidade. pode me dar mais detalhes?"
    
    elif "horário" in user_input():
        return "🕒 Funcionamos de segunda a sexta, das 8:30 as 17:00"
    
    elif "serviço" in user_input():
        return "🛠️ Trabalhamos com manutençaõ de veiculos, reparos esteticos e lavagem completa do mesmo"
    
    elif "contato" in user_input():
        return "📞 Você pode entrar em contato pelo telefone: 19999999999 ou pelo e-mail: contato@empresa.com"
    
    elif "sair" in user_input():
        return "👋 Encerrando atendimento. Até mais!"
    
    else:
        return "Descuple, não entendi. Pode repetir?"
    
def chatbot():
    print("Chatbot iniciado! (digite 'sair' para encerrar)\n")

    while True:
        user_input = input("Você: ")

        response = get_response(user_input)
        print("Bot:", response)

        if "encerrando" in response.lower():
            break
if __name__ == "__main__":
    chatbot()