import Pyro4


#@Pyro4.expose torna os métodos da classe acessíveis para chamadas remotas
@Pyro4.expose
class CalculadoraImpl(object):
    def soma(self, a, b):
        print(f"Servidor: Recebido soma({a}, {b})")
        return a + b

    def subt(self, a, b):
        print(f"Servidor: Recebido subt({a}, {b})")
        return a - b

    def mult(self, a, b):
        print(f"Servidor: Recebido mult({a}, {b})")
        return a * b

    def divi(self, a, b):
        print(f"Servidor: Recebido divi({a}, {b})")
        if b == 0:
            return 0
        else:
            return a // b
        
    def _cifra_cesar(self, texto, chave):
        resultado = ""
        try:
            for char in texto:
                # Pega o valor ASCII, aplica a chave e converte de volta
                novo_valor_ascii = ord(char) + chave
                resultado += chr(novo_valor_ascii)
        except Exception as e:
            print(f"Erro na cifra: {e}. Caractere inválido.")
            return "[ERRO]"
        return resultado

    @Pyro4.expose
    def criptografar(self, texto_plano):
        chave_simples = 3
        print(f"Servidor: Criptografando '{texto_plano}'")
        return self._cifra_cesar(texto_plano, chave_simples)

    @Pyro4.expose
    def descriptografar(self, texto_cifrado):
        chave_simples = 3
        print(f"Servidor: Descriptografando '{texto_cifrado}'")
        # Aplica a chave inversa (-3 nesse caso)
        return self._cifra_cesar(texto_cifrado, -chave_simples)