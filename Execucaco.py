# Importa o módulo padrão usado para escrever testes unitários.
import unittest

# Importa as duas funções do programa que serão verificadas.
from overwatch_info import buscar_personagem, formatar_personagem


# Cria a classe que agrupa os testes do projeto.
class OverwatchInfoTests(unittest.TestCase):
    # Testa a busca de nomes independentemente de maiúsculas e acentos.
    def test_busca_ignora_maiusculas_e_acento(self):
        # Busca Lúcio usando uma escrita sem acento.
        personagem = buscar_personagem("lucio")

        # Confere que a busca encontrou um personagem.
        self.assertIsNotNone(personagem)
        # Confere que o nome retornado foi Lúcio.
        self.assertEqual(personagem["nome"], "Lúcio")
        # Confere que a função retornada foi Suporte.
        self.assertEqual(personagem["funcao"], "Suporte")

    # Testa o resultado obtido ao pesquisar um personagem inexistente.
    def test_personagem_inexistente_retorna_none(self):
        # Confere que a busca inexistente retorna None.
        self.assertIsNone(buscar_personagem("Personagem inexistente"))

    # Testa se o texto formatado contém todos os campos esperados.
    def test_formatacao_mostra_todos_os_campos(self):
        # Busca o personagem Ana para usar nos testes de formatação.
        personagem = buscar_personagem("Ana")
        # Converte os dados da personagem Ana em texto exibível.
        texto = formatar_personagem(personagem)

        # Percorre cada campo que deve aparecer na saída formatada.
        for campo in (
            # Define o campo Nome como obrigatório.
            "Nome:",
            # Define o campo Função como obrigatório.
            "Função:",
            # Define o campo Idade como obrigatório.
            "Idade:",
            # Define o campo Origem como obrigatório.
            "Origem:",
            # Define o campo Arma como obrigatório.
            "Arma:",
            # Define o campo Habilidades como obrigatório.
            "Habilidades:",
            # Define o campo Habilidade máxima como obrigatório.
            "Habilidade máxima:",
        ):
            # Confere que o campo atual existe no texto formatado.
            self.assertIn(campo, texto)


# Executa a suíte de testes ao iniciar este arquivo diretamente.
if __name__ == "__main__":
    # Inicia a execução dos testes definidos na classe.
    unittest.main()
