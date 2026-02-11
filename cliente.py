import Pyro4
import tkinter as tk
from tkinter import simpledialog, messagebox

root = tk.Tk()
root.withdraw()

try:
    calculadora = Pyro4.Proxy("PYRONAME:Calculadora")

    while True:
        menu_text = (" 1 - Somar \n 2 - Subtrair\n 3 - Multiplicação\n 4 - Divisão\n"
                     " 5 - Criptografar Texto\n 6 - Descriptografar Texto\n\n"
                     "(Feche esta caixa ou clique em Cancelar para sair)")
        
        menu = simpledialog.askstring("Calculadora/Cripto (Pyro4)", menu_text)

        if menu is None:
            print("Cliente encerrado.")
            break

        try:
            if menu == "1":
                x = simpledialog.askinteger("Somar", "A: ")
                y = simpledialog.askinteger("Somar", "B: ")
                if x is not None and y is not None:
                    resultado = calculadora.soma(x, y)
                    messagebox.showinfo("Resultado", f"Soma: {resultado}")
            
            elif menu == "2":
                x = simpledialog.askinteger("Subtrair", "A: ")
                y = simpledialog.askinteger("Subtrair", "B: ")
                if x is not None and y is not None:
                    resultado = calculadora.subt(x, y)
                    messagebox.showinfo("Resultado", f"Subtração: {resultado}")
            
            elif menu == "3":
                x = simpledialog.askinteger("Multiplicação", "A: ")
                y = simpledialog.askinteger("Multiplicação", "B: ")
                if x is not None and y is not None:
                    resultado = calculadora.mult(x, y)
                    messagebox.showinfo("Resultado", f"Multiplicação: {resultado}")
            
            elif menu == "4":
                x = simpledialog.askinteger("Divisão", "A: ")
                y = simpledialog.askinteger("Divisão", "B: ")
                if x is not None and y is not None:
                    resultado = calculadora.divi(x, y)
                    messagebox.showinfo("Resultado", f"Divisão: {resultado}")
            
            elif menu == "5":
                # Pede um texto ao invés de um número
                texto = simpledialog.askstring("Criptografar", "Digite o texto:")
                if texto is not None: # Verifica se o usuário não cancelou
                    resultado = calculadora.criptografar(texto)
                    messagebox.showinfo("Resultado", f"Texto Cifrado:\n{resultado}")
            
            elif menu == "6":
                # Pede o texto cifrado
                texto_cifrado = simpledialog.askstring("Descriptografar", "Digite o texto cifrado:")
                if texto_cifrado is not None:
                    resultado = calculadora.descriptografar(texto_cifrado)
                    messagebox.showinfo("Resultado", f"Texto Original:\n{resultado}")

            else:
                messagebox.showwarning("Erro", "Opção inválida. Tente novamente.")
        
        except (TypeError, ValueError):
            messagebox.showwarning("Cancelado", "Entrada cancelada.")
        except Exception as e:
            messagebox.showerror("Erro de Comunicação", f"Erro ao chamar o servidor: {e}")
            break

except Pyro4.errors.NamingError:
    msg_erro = ("Não foi possível localizar o objeto 'Calculadora'.\n\n"
                "Verifique se o Name Server ('pyro4-ns') e o 'servidor.py' estão em execução.")
    print(msg_erro)
    messagebox.showerror("Erro de Conexão", msg_erro)
except Exception as e:
    print(f"Erro inesperado no cliente: {e}")
    messagebox.showerror("Erro Inesperado", f"Ocorreu um erro: {e}")