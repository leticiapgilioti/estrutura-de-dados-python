#Crie uma pilha para simular o histórico de páginas visitadas em um navegador.

#O programa deve:

#criar uma pilha vazia;
#empilhar três páginas visitadas;
#mostrar a página atual, ou seja, o topo da pilha;
#simular o botão "voltar", removendo a página atual;
#mostrar qual página passou a ser a atual.

historico = []

historico.append("github")
historico.append("youtube")
historico.append("whatsapp")

print(f"página atual: ",historico[-1])
print(f"voltar: ",historico.pop())
print(f"pagina atual: ",historico[-1])


