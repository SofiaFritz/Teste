# Documentação: descreve a finalidade geral do script.
"""Consulta simples das informações dos personagens de Overwatch."""

# Importa unicodedata para trabalhar com caracteres acentuados.
import unicodedata


# Define a lista com os dados de todos os personagens.
PERSONAGENS = [
    {"nome": "D.Va", "funcao": "Tanque", "idade": "21", "origem": "Busan, Coreia do Sul", "arma": "Canhões de Fusão / Pistola de Luz", "habilidades": ["Matriz de Defesa", "Propulsores", "Micromísseis", "Ejetar"], "habilidade_ultima": "Autodestruir / Chamar Mecha"},
    {"nome": "D.mon", "funcao": "Tanque", "idade": "Desconhecida (aprox. 20)", "origem": "Busan, Coreia do Sul", "arma": "Lança de Fótons e Escudo (Conceito)", "habilidades": ["Escudo de Barreira", "Investida de Mecha", "Corte Giratório"], "habilidade_ultima": "Sobrecarga do Mecha (Conceito)"},
    {"nome": "Doomfist", "funcao": "Tanque", "idade": "47", "origem": "Oyo, Nigéria", "arma": "Canhão de Mão", "habilidades": ["Soco Foguete", "Abalo Sísmico", "Bloqueio Poderoso"], "habilidade_ultima": "Impacto Meteoro"},
    {"nome": "Hazard", "funcao": "Tanque", "idade": "24", "origem": "Glasgow, Escócia", "arma": "Espingarda de Ossos", "habilidades": ["Salto Violento", "Guarda Espinhosa", "Muralha Pontiaguda"], "habilidade_ultima": "Chuva de Espinhos"},
    {"nome": "Junker Queen", "funcao": "Tanque", "idade": "31", "origem": "Junkertown, Austrália", "arma": "Espingarda de Dispersão", "habilidades": ["Lâmina Serrilhada", "Brado Comandante", "Carnificina"], "habilidade_ultima": "Massacre"},
    {"nome": "Mauga", "funcao": "Tanque", "idade": "37", "origem": "Samoa", "arma": "Metralhadoras Chaingun Incendiária e Volátil", "habilidades": ["Atropelar", "Sobrecarga Cardíaca"], "habilidade_ultima": "Luta na Jaula"},
    {"nome": "Orisa", "funcao": "Tanque", "idade": "1 (ano de fabricação)", "origem": "Numbani", "arma": "Metralhadora de Fusão Aprimorada", "habilidades": ["Dardo de Energia", "Fortificar", "Giro de Dardo"], "habilidade_ultima": "Surto Terra"},
    {"nome": "Ramattra", "funcao": "Tanque", "idade": "28", "origem": "Monastério de Shambali, Nepal", "arma": "Cajado do Vazio / Punhos (Forma Nêmesis)", "habilidades": ["Barreira do Vazio", "Forma Nêmesis", "Vórtice Voraz"], "habilidade_ultima": "Aniquilação"},
    {"nome": "Reinhardt", "funcao": "Tanque", "idade": "63", "origem": "Stuttgart, Alemanha", "arma": "Martelo Propulsor", "habilidades": ["Campo de Barreira", "Investida", "Tiro Flamejante"], "habilidade_ultima": "Abalo Terrestre"},
    {"nome": "Roadhog", "funcao": "Tanque", "idade": "50", "origem": "Junkertown, Austrália", "arma": "Arma de Sucata", "habilidades": ["Gancho de Corrente", "Pegando Fôlego", "Armadilha de Porco"], "habilidade_ultima": "Cair Matando"},
    {"nome": "Sigma", "funcao": "Tanque", "idade": "64", "origem": "Haia, Países Baixos", "arma": "Hiperesferas", "habilidades": ["Barreira Experimental", "Aperto Cinético", "Acreção"], "habilidade_ultima": "Fluxo Gravitacional"},
    {"nome": "Winston", "funcao": "Tanque", "idade": "31", "origem": "Colônia Lunar Horizon", "arma": "Canhão de Tesla", "habilidades": ["Salto a Jato", "Projetor de Barreira"], "habilidade_ultima": "Fúria Primata"},
    {"nome": "Wrecking Ball", "funcao": "Tanque", "idade": "16", "origem": "Colônia Lunar Horizon", "arma": "Canhões Quadruplos", "habilidades": ["Rolar", "Garra", "Escudo Adaptativo", "Bate-estaca"], "habilidade_ultima": "Campo Minado"},
    {"nome": "Zarya", "funcao": "Tanque", "idade": "30", "origem": "Krasnoyarsk, Rússia", "arma": "Canhão de Partículas", "habilidades": ["Barreira de Partículas", "Barreira Projetada"], "habilidade_ultima": "Surto de Grávitons"},
    {"nome": "Domina", "funcao": "Tanque", "idade": "Desconhecida", "origem": "Desconhecida", "arma": "Canhão de Energia Pesada (Conceito)", "habilidades": ["Barreira Refletora", "Pulso de Repulsão", "Armadura Reativa"], "habilidade_ultima": "Domínio Absoluto (Conceito)"},
    {"nome": "Anran", "funcao": "Dano", "idade": "Desconhecida", "origem": "Desconhecida", "arma": "Glaive de Fogo / Lâminas (Conceito)", "habilidades": ["Avanço Flamejante", "Chute Giratório", "Fúria Solar"], "habilidade_ultima": "Explosão de Cinzas (Conceito)"},
    {"nome": "Ashe", "funcao": "Dano", "idade": "41", "origem": "Deadlock Gorge, EUA", "arma": "A Víbora", "habilidades": ["Escopeta de Cano Cerrado", "Dinamite"], "habilidade_ultima": "B.O.B."},
    {"nome": "Bastion", "funcao": "Dano", "idade": "32", "origem": "Desconhecida", "arma": "Configuração: Reconhecimento / Assalto", "habilidades": ["Reconfigurar", "Granada Tática A-36"], "habilidade_ultima": "Configuração: Artilharia"},
    {"nome": "Cassidy", "funcao": "Dano", "idade": "39", "origem": "Santa Fé, EUA", "arma": "Pacificador", "habilidades": ["Rolamento de Combate", "Granada de Concussão Magnética"], "habilidade_ultima": "Tiro Certeiro"},
    {"nome": "Echo", "funcao": "Dano", "idade": "14 (anos desde ativação)", "origem": "Singapura", "arma": "Tiro Triplo", "habilidades": ["Bombas Grudentas", "Voo", "Feixe Focado"], "habilidade_ultima": "Duplicar"},
    {"nome": "Emre", "funcao": "Dano", "idade": "Desconhecida (aprox. 40)", "origem": "Istambul, Turquia", "arma": "Rifle Tático de Precisão (Conceito)", "habilidades": ["Granada de Fumaça", "Rastreador de Alvos", "Rolamento Tático"], "habilidade_ultima": "Ataque Orbital (Conceito)"},
    {"nome": "Freja", "funcao": "Dano", "idade": "Desconhecida", "origem": "Dinamarca", "arma": "Besta Automática", "habilidades": ["Avanço Rápido", "Salto Corrente", "Flecha Explosiva"], "habilidade_ultima": "Boleadeira"},
    {"nome": "Genji", "funcao": "Dano", "idade": "37", "origem": "Hanamura, Japão", "arma": "Shurikens", "habilidades": ["Desviar", "Golpe Veloz", "Ciber-agilidade"], "habilidade_ultima": "Lâmina do Dragão"},
    {"nome": "Hanzo", "funcao": "Dano", "idade": "40", "origem": "Hanamura, Japão", "arma": "Arco da Tempestade", "habilidades": ["Flecha Sônica", "Flechas da Tempestade", "Salto"], "habilidade_ultima": "Golpe do Dragão"},
    {"nome": "Junkrat", "funcao": "Dano", "idade": "27", "origem": "Junkertown, Austrália", "arma": "Lançador de Granadas", "habilidades": ["Mina de Concussão", "Armadilha de Aço", "Caos Total (Passiva)"], "habilidade_ultima": "Pneu da Morte"},
    {"nome": "Mei", "funcao": "Dano", "idade": "33", "origem": "Xi'an, China", "arma": "Aniquilador Endotérmico", "habilidades": ["Congelamento Criogênico", "Muralha de Gelo"], "habilidade_ultima": "Nevasca"},
    {"nome": "Pharah", "funcao": "Dano", "idade": "34", "origem": "Gizé, Egito", "arma": "Lançador de Foguetes", "habilidades": ["Salto Foguete", "Explosão Concussiva", "Impulso a Jato"], "habilidade_ultima": "Bombardeio"},
    {"nome": "Reaper", "funcao": "Dano", "idade": "60", "origem": "Los Angeles, EUA", "arma": "Espingardas Infernais", "habilidades": ["Forma Fantasma", "Passos das Sombras"], "habilidade_ultima": "Desabrochar da Morte"},
    {"nome": "Sierra", "funcao": "Dano", "idade": "Desconhecida", "origem": "Desconhecida", "arma": "Rifle de Pulso (Conceito)", "habilidades": ["Camuflagem Óptica", "Dardo Rastreador", "Salto Duplo"], "habilidade_ultima": "Visão Tática Aprimorada (Conceito)"},
    {"nome": "Shion", "funcao": "Dano", "idade": "Desconhecida", "origem": "Desconhecida", "arma": "Katana de Energia (Conceito)", "habilidades": ["Corte Dimensional", "Esquiva Sombria", "Lâmina Espectral"], "habilidade_ultima": "Tempestade de Cortes (Conceito)"},
    {"nome": "Sojourn", "funcao": "Dano", "idade": "51", "origem": "Toronto, Canadá", "arma": "Fuzil Eletromagnético", "habilidades": ["Deslizamento Energizado", "Tiro Disruptor"], "habilidade_ultima": "Sobrecarga"},
    {"nome": "Soldado: 76", "funcao": "Dano", "idade": "58", "origem": "Bloomington, EUA", "arma": "Rifle de Pulso Pesado", "habilidades": ["Foguetes Hélix", "Disparada", "Campo Biótico"], "habilidade_ultima": "Visor Tático"},
    {"nome": "Symmetra", "funcao": "Dano", "idade": "30", "origem": "Utopaea, Índia", "arma": "Projetor de Fótons", "habilidades": ["Torre de Sentinela", "Teletransportador"], "habilidade_ultima": "Barreira de Fótons"},
    {"nome": "Torbjörn", "funcao": "Dano", "idade": "59", "origem": "Gotemburgo, Suécia", "arma": "Rebitadeira / Martelo de Forja", "habilidades": ["Instalar Torre", "Sobrecarga"], "habilidade_ultima": "Núcleo Fundido"},
    {"nome": "Tracer", "funcao": "Dano", "idade": "28", "origem": "Londres, Inglaterra", "arma": "Pistolas Eletromagnéticas", "habilidades": ["Blink", "Recordação"], "habilidade_ultima": "Bomba Eletromagnética"},
    {"nome": "Vendetta", "funcao": "Dano", "idade": "Desconhecida", "origem": "Itália", "arma": "Espada de Energia / Lâmina Pesada (Conceito)", "habilidades": ["Avanço Cortante", "Defesa de Aço", "Marca de Vingança"], "habilidade_ultima": "Execução Gladiadora (Conceito)"},
    {"nome": "Venture", "funcao": "Dano", "idade": "26", "origem": "Canadá / México", "arma": "Escavadeira Inteligente", "habilidades": ["Escavar", "Avanço de Broca"], "habilidade_ultima": "Choque Tectônico"},
    {"nome": "Widowmaker", "funcao": "Dano", "idade": "35", "origem": "Annecy, França", "arma": "Beijo da Viúva", "habilidades": ["Arpéu", "Mina Venenosa"], "habilidade_ultima": "Visão Infravermelha"},
    {"nome": "Hudson", "funcao": "Dano", "idade": "Desconhecida", "origem": "Desconhecida", "arma": "Rifle de Assalto Pesado (Conceito)", "habilidades": ["Granada de Fragmentação", "Cobertura Tática", "Estimulante"], "habilidade_ultima": "Fogo de Supressão (Conceito)"},
    {"nome": "Ana", "funcao": "Suporte", "idade": "62", "origem": "Cairo, Egito", "arma": "Rifle Biótico", "habilidades": ["Dardo Sonífero", "Granada Biótica"], "habilidade_ultima": "Estimulante"},
    {"nome": "Baptiste", "funcao": "Suporte", "idade": "38", "origem": "Tortuga, Haiti", "arma": "Lançador Biótico", "habilidades": ["Rajada Regeneradora", "Campo de Imortalidade", "Exobotas"], "habilidade_ultima": "Matriz Amplificadora"},
    {"nome": "Brigitte", "funcao": "Suporte", "idade": "25", "origem": "Gotemburgo, Suécia", "arma": "Mangual a Jato", "habilidades": ["Kit de Reparo", "Disparo Açoite", "Escudo-barreira", "Golpe de Escudo"], "habilidade_ultima": "Reagrupar"},
    {"nome": "Illari", "funcao": "Suporte", "idade": "18", "origem": "Runasapi, Peru", "arma": "Rifle Solar", "habilidades": ["Erupção", "Pilar de Cura"], "habilidade_ultima": "Sol Cativo"},
    {"nome": "Jetpack Cat", "funcao": "Suporte", "idade": "Desconhecida", "origem": "Suécia (Conceito)", "arma": "Canhão de Fios de Lã / Laser (Conceito)", "habilidades": ["Propulsor Felino", "Ronronar Curativo", "Arranhão Rápido"], "habilidade_ultima": "Queda de Gato (Conceito)"},
    {"nome": "Juno", "funcao": "Suporte", "idade": "19", "origem": "Marte", "arma": "Mediblaster", "habilidades": ["Torpedos Pulsares", "Planeio", "Hiperanel"], "habilidade_ultima": "Raio Orbital"},
    {"nome": "Kiriko", "funcao": "Suporte", "idade": "21", "origem": "Kanezaka, Japão", "arma": "Ofuda de Cura / Kunai", "habilidades": ["Passo Veloz", "Suzu de Proteção", "Escalar Paredes"], "habilidade_ultima": "Corrida da Kitsune"},
    {"nome": "Lifeweaver", "funcao": "Suporte", "idade": "31", "origem": "Chiang Mai, Tailândia", "arma": "Flor da Cura / Saraivada de Espinhos", "habilidades": ["Plataforma de Pétalas", "Ímpeto Rejuvenescedor", "Aperto Vital"], "habilidade_ultima": "Árvore da Vida"},
    {"nome": "Lúcio", "funcao": "Suporte", "idade": "28", "origem": "Rio de Janeiro, Brasil", "arma": "Amplificador Sônico", "habilidades": ["Transição", "Solta o Som", "Onda Sonora", "Andar na Parede"], "habilidade_ultima": "Barreira de Som"},
    {"nome": "Mercy", "funcao": "Suporte", "idade": "39", "origem": "Zurique, Suíça", "arma": "Bastão de Caduceu / Pistola de Caduceu", "habilidades": ["Anjo da Guarda", "Ressurreição", "Descida Angelical"], "habilidade_ultima": "Valquíria"},
    {"nome": "Mizuki", "funcao": "Suporte", "idade": "Desconhecida", "origem": "Japão", "arma": "Orbes Espirituais (Conceito)", "habilidades": ["Vínculo de Cura", "Névoa Protetora", "Salto Etéreo"], "habilidade_ultima": "Santuário da Água (Conceito)"},
    {"nome": "Moira", "funcao": "Suporte", "idade": "50", "origem": "Dublin, Irlanda", "arma": "Aperto Biótico", "habilidades": ["Orbe Biótico", "Desvanecer"], "habilidade_ultima": "Coalescência"},
    {"nome": "Zenyatta", "funcao": "Suporte", "idade": "33", "origem": "Monastério de Shambali, Nepal", "arma": "Orbe da Destruição", "habilidades": ["Orbe da Harmonia", "Orbe da Discórdia", "Chute Rápido"], "habilidade_ultima": "Transcendência"},
    {"nome": "Sombra", "funcao": "Suporte", "idade": "32", "origem": "Dorado, México", "arma": "Pistola Automática", "habilidades": ["Hackear (Rework de Suporte)", "Furtividade", "Translocador"], "habilidade_ultima": "PEM"},
    {"nome": "Doctrine", "funcao": "Suporte", "idade": "Desconhecida", "origem": "Desconhecida", "arma": "Injetor de Nanobots (Conceito)", "habilidades": ["Pulso Regenerador", "Escudo Tático", "Análise de Campo"], "habilidade_ultima": "Protocolo de Emergência (Conceito)"},
]


# Define a função que remove acentos e padroniza um texto.
def normalizar(texto):
    # Normaliza o texto separando letras dos sinais diacríticos.
    texto_sem_acento = unicodedata.normalize("NFKD", texto)
    # Remove acentos, converte para minúsculas e elimina espaços laterais.
    return "".join(char for char in texto_sem_acento if not unicodedata.combining(char)).casefold().strip()


# Define a função que procura um personagem pelo nome.
def buscar_personagem(nome):
    # Normaliza o nome informado pelo usuário antes da comparação.
    nome_normalizado = normalizar(nome)
    # Inicia a busca e prepara o retorno do personagem encontrado.
    return next(
        # Percorre os personagens e compara seus nomes normalizados.
        (personagem for personagem in PERSONAGENS if normalizar(personagem["nome"]) == nome_normalizado),
        # Retorna None quando nenhum personagem corresponde à busca.
        None,
    )


# Define a função que transforma os dados em texto legível.
def formatar_personagem(personagem):
    # Cria uma lista para reunir as informações formatadas.
    linhas = [
        # Formata o nome do personagem.
        f"Nome: {personagem['nome']}",
        # Formata a função do personagem.
        f"Função: {personagem['funcao']}",
        # Formata a idade do personagem.
        f"Idade: {personagem['idade']}",
        # Formata a origem do personagem.
        f"Origem: {personagem['origem']}",
        # Formata a arma do personagem.
        f"Arma: {personagem['arma']}",
        # Une todas as habilidades em uma string separada por vírgulas.
        "Habilidades: " + ", ".join(personagem["habilidades"]),
        # Formata o nome da habilidade máxima do personagem.
        f"Habilidade máxima: {personagem['habilidade_ultima']}",
    # Fecha uma estrutura de dados ou uma chamada da linguagem.
    ]
    # Une todas as linhas usando quebras de linha.
    return "\n".join(linhas)


# Define a função principal responsável pela interação com o usuário.
def main():
    # Exibe o título da lista de personagens disponíveis.
    print("Personagens disponíveis:")
    # Obtém todos os nomes e os separa por vírgulas.
    print(", ".join(personagem["nome"] for personagem in PERSONAGENS))

    # Repete o menu até o usuário escolher sair.
    while True:
        # Solicita o nome de um personagem e remove espaços laterais.
        nome = input("\nDigite o nome do personagem (ou 'sair'): ").strip()
        # Verifica se o texto digitado corresponde a um comando de saída.
        if normalizar(nome) in {"sair", "exit"}:
            # Exibe uma mensagem de despedida.
            print("Até logo!")
            # Encerra o loop principal.
            break

        # Procura o personagem pelo nome informado.
        personagem = buscar_personagem(nome)
        # Verifica se a busca não encontrou o personagem.
        if personagem is None:
            # Informa que o personagem digitado não existe na lista.
            print("Personagem não encontrado.")
            # Reinicia o loop sem executar o restante desta interação.
            continue

        # Exibe os dados formatados do personagem encontrado.
        print("\n" + formatar_personagem(personagem))
      

# Executa main somente quando este arquivo é iniciado diretamente.
if __name__ == "__main__":
    # Inicia a execução principal do programa.
    main()
