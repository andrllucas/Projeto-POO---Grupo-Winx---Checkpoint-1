arq = open('urls.txt','r')
urls = arq.read().splitlines()

class No:
    def __init__(self, carga, ant: 'No' = None, prox: 'No' = None):
        self.carga=carga
        self.ant=ant
        self.prox=prox

class Historico:
    def __init__(self, cabeca: 'No' = None, cauda: 'No' = None):
        self.cabeca = cabeca
        self.cauda = cauda

    def imprimir_lista(self):
        atual = self.cabeca
        while atual is not None:
            print(str(atual.carga))
            atual = atual.prox

    def inserir_url_no_final(self, url):
        novo: 'No' = No(url)
        if self.cabeca is None:
            self.cabeca = self.cauda = novo
        else:
            novo.ant = self.cauda
            novo.ant.prox = novo
            self.cauda = novo

    def retornar_anterior(self, url: str):
        atual = self.cabeca
        while atual.carga is not url:
            atual = atual.prox
        return atual.ant.carga

class Interface():
    def __init__(self, home):
        self.historico: 'Historico' = Historico()
        self.home: 'No' = No('')

    def executar(self):
        barra_de_busca=''
        hist_interface = []
        while True:
            print(f'\nHistórico: {hist_interface}')
            print('Home: ', self.home.carga)
            print('Digite a url ou #back para retornar à última página visitada.')
            barra_de_busca=input('url: ')
            primeira_busca=barra_de_busca

            if barra_de_busca in urls:
                self.home.carga = barra_de_busca
                self.historico.inserir_url_no_final(self.home.carga)
                hist_interface.append(barra_de_busca)
                self.historico.imprimir_lista()
                print('\n')
                print('-' * 50)
                print('Url encontrada!😊')
                print('-'*50)
            elif barra_de_busca == '#back':
                self.home.carga = self.historico.retornar_anterior(self.home.carga)
            elif barra_de_busca == '#add':
                arq = open('urls.txt', 'a')
                cadastrar = '\n' + input('\nDigite a URL que deseja cadastrar: ')
                arq.write(cadastrar)
                arq.close()
                urls.append(cadastrar)
                print('URL cadastrada :)')
            elif barra_de_busca == '#exit':
                print('Encerrando browser... 😴')
                break
            else:
                print('-'*50)
                print('Url não encontrada 😔')
                print('-'*50)

pesquisa = Interface('')
pesquisa.executar()