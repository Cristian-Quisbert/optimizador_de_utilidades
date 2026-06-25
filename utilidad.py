import tkinter as tk

from tkinter import messagebox

import sympy as sp


def calcular_optimizacion():

    try:

        x = sp.Symbol('x')
        
        A = float(entry_A.get())
        B = float(entry_B.get())
        C_ing = float(entry_C_ing.get())
        
        
        D = float(entry_D.get())
        E = float(entry_E.get())
        F = float(entry_F.get())
        
        
        
        I = A * x**2 + B * x + C_ing
        
        C = D * x**2 + E * x + F
        
        
        U = I - C
        
        
        U_derivada = sp.diff(U, x)
        
        
        soluciones = sp.solve(U_derivada, x)
        
        
        if not soluciones:
        
            lbl_resultado.config(text="No se encontro ningún punto critico unico.")
        
            return
            
        
        x_max = float(soluciones[0])
        
        
        utilidad_max = float(U.subs(x, x_max))
        
        
        lbl_resultado.config(
            text=f"U(x) = {sp.simplify(U)}\n"
                 f"U'(x) = {U_derivada}\n\n"
                 f"Cantidad optima (x): {x_max:.2f}\n"
        )
        
    except ValueError:
        
        messagebox.showerror("Error", "Por favor, ingresa coeficientes numericos validos.")


ventana = tk.Tk()

ventana.title("Calculadora")

tk.Label(ventana, text="INGRESO: Ax^2 + Bx + C").pack()


tk.Label(ventana, text="A:").pack()
entry_A = tk.Entry(ventana)         
entry_A.pack()                      


tk.Label(ventana, text="B:").pack()
entry_B = tk.Entry(ventana)        
entry_B.pack()                     


tk.Label(ventana, text="C:").pack()
entry_C_ing = tk.Entry(ventana)      
entry_C_ing.pack()                   


tk.Label(ventana, text="COSTO: Dx^2 + Ex + F").pack()


tk.Label(ventana, text="D:").pack()
entry_D = tk.Entry(ventana)          
entry_D.pack()                       


tk.Label(ventana, text="E:").pack()
entry_E = tk.Entry(ventana)          
entry_E.pack()                       


tk.Label(ventana, text="F:").pack()
entry_F = tk.Entry(ventana)          
entry_F.pack()                       





btn_calcular = tk.Button(ventana, text="Calcular", command=calcular_optimizacion)

btn_calcular.pack()


lbl_resultado = tk.Label(ventana, text="")

lbl_resultado.pack()


ventana.mainloop()