class Restaurante:
    restaurantes = []
    def __init__(self, nome, categoria):
        # self = referencia + atributos obrigatorios
        #todo restaurante vai ser criado com as mesmas caract.
        self.nome = nome.title()
        self.categoria = categoria
        self._ativo = False
        Restaurante.restaurantes.append(self) #add objetos na lista

    def __str__(self):
        return f'{self.nome} | {self.categoria}'

    def listar_restaurantes():
        print('Nome do Restaurante | Categoria | Status')
        for restaurante in Restaurante.restaurantes:
            print(f'{restaurante.nome} | {restaurante.categoria} | {restaurante.ativo}')

    #self._ativo muda o status de true ou false, a gnt espera q a pessoa nao use, mas q use a property
    # ele muda como atributo é lido pelo terminal I decorator do python    
    @property
    def ativo(self):
        return 'ativado' if self._ativo else 'desativo'


restaurante_praca = Restaurante('Bistro', 'Italiana') 
restaurante_pizza = Restaurante('Pizza Place', 'Fast food')
#com def init, precisa colocar as infos no () do restaurante


# dir = mostra as propoiedades dos objetos ou classe
# vars = mostra as caracteristicas colocadas pela gnt dos atributos da classe, em formato de dicionario
Restaurante.listar_restaurantes()
