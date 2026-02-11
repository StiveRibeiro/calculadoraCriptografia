import Pyro4
from calculadora_impl import CalculadoraImpl


try:
    daemon = Pyro4.Daemon()
    ns = Pyro4.locateNS(host="localhost", port=9090)
    calc_instancia = CalculadoraImpl()
    uri = daemon.register(calc_instancia)
    ns.register("Calculadora", uri)
    
    print("Servidor conectado e registrado como 'Calculadora'. Aguardando chamadas...")
    daemon.requestLoop()

except Pyro4.errors.NamingError as e:
    print("Erro: Não foi possível localizar o Name Server.")
    print("Por favor, execute 'pyro4-ns' em um terminal separado antes de iniciar o servidor.")
    print(f"Detalhes: {e}")
except Exception as e:
    print(f"Erro no servidor: {e}")