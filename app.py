from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

class No:
    """Classe que representa um nó da lista encadeada"""
    def __init__(self, cidade):
        self.cidade = cidade
        self.proximo = None

class ListaEncadeadaCidades:
    """Classe que implementa uma lista encadeada de cidades"""
    
    def __init__(self):
        self.cabeca = None
    
    def inserir_inicio(self, cidade):
        """Insere uma cidade no início da lista"""
        novo_no = No(cidade)
        novo_no.proximo = self.cabeca
        self.cabeca = novo_no
        return f"Cidade '{cidade}' inserida no início."
    
    def inserir_final(self, cidade):
        """Insere uma cidade no final da lista"""
        novo_no = No(cidade)
        
        if self.cabeca is None:
            self.cabeca = novo_no
        else:
            atual = self.cabeca
            while atual.proximo is not None:
                atual = atual.proximo
            atual.proximo = novo_no
        
        return f"Cidade '{cidade}' inserida no final."
    
    def remover(self, cidade):
        """Remove uma cidade específica da lista"""
        if self.cabeca is None:
            return "Lista vazia. Nenhuma cidade para remover.", False
        
        # Caso especial: remoção do primeiro elemento
        if self.cabeca.cidade == cidade:
            self.cabeca = self.cabeca.proximo
            return f"Cidade '{cidade}' removida.", True
        
        # Busca pela cidade a ser removida
        anterior = self.cabeca
        atual = self.cabeca.proximo
        
        while atual is not None:
            if atual.cidade == cidade:
                anterior.proximo = atual.proximo
                return f"Cidade '{cidade}' removida.", True
            anterior = atual
            atual = atual.proximo
        
        return f"Cidade '{cidade}' não encontrada na lista.", False
    
    def exibir(self):
        """Exibe todas as cidades da lista"""
        if self.cabeca is None:
            return "Lista vazia.", []
        
        cidades = []
        atual = self.cabeca
        while atual is not None:
            cidades.append(atual.cidade)
            atual = atual.proximo
        
        return "Cidades na lista:", cidades
    
    def esta_vazia(self):
        """Verifica se a lista está vazia"""
        return self.cabeca is None

# Instância global da lista
lista_cidades = ListaEncadeadaCidades()

@app.route('/', methods=['GET', 'POST'])
def index():
    mensagem = ""
    cidades = []
    
    if request.method == 'POST':
        acao = request.form.get('acao')
        
        if acao == 'inserir_inicio':
            cidade = request.form.get('cidade', '').strip()
            if cidade:
                mensagem = lista_cidades.inserir_inicio(cidade)
            else:
                mensagem = "Nome da cidade não pode ser vazio!"
        
        elif acao == 'inserir_final':
            cidade = request.form.get('cidade', '').strip()
            if cidade:
                mensagem = lista_cidades.inserir_final(cidade)
            else:
                mensagem = "Nome da cidade não pode ser vazio!"
        
        elif acao == 'remover':
            cidade = request.form.get('cidade', '').strip()
            if cidade:
                mensagem, _ = lista_cidades.remover(cidade)
            else:
                mensagem = "Nome da cidade não pode ser vazio!"
        
        elif acao == 'exibir':
            mensagem, cidades = lista_cidades.exibir()
        
        return redirect(url_for('index', mensagem=mensagem, cidades=cidades))
    
    # Obter parâmetros da URL para exibir mensagens e lista
    mensagem = request.args.get('mensagem', '')
    cidades_str = request.args.get('cidades', '')
    
    if cidades_str:
        cidades = cidades_str.split('|')
    else:
        _, cidades = lista_cidades.exibir()
    
    return render_template('index.html', mensagem=mensagem, cidades=cidades)

if __name__ == '__main__':
    app.run(debug=True)