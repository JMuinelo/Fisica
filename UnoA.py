import matplotlib.pyplot as plt
import numpy as np

g = 9.81

def trayectoriaSinAireA(v0,theta):
    #y(x)
    tiempoDeVuelo = 2*v0*np.sin(np.radians(theta))/g
    tiempoVar = np.linspace(0,tiempoDeVuelo,1000) #crea un array de 1000 intervalos regulares entre 0 y tiempoDeVuelo, la usamos para simular la variable continua t

    PosicionEnX = v0*np.cos(np.radians(theta))*tiempoVar + 0
    PosicionEnY = -(g)*tiempoVar*tiempoVar/2 + v0*np.sin(np.radians(theta))*tiempoVar + 0

    plt.plot(PosicionEnX,PosicionEnY)
    plt.grid(True)
    plt.title("Posicion y(x) sin resistencia al aire, sin Método de Euler")
    plt.xlabel("Distancia x")
    plt.ylabel("Altura y")
    plt.show()

def trayectoriaSinAireB(v0,theta,dt):
    
    posicionActualX = 0
    posicionActualY = 0
    vx=v0*np.cos(np.radians(theta))
    vy=v0*np.sin(np.radians(theta))
    ay=-g #const
    ax=0 #const
    conjuntoDeX=[]
    conjuntoDeY=[]

    
    
    while(posicionActualY>=0):
        vx = vx + ax*dt
        vy= vy + ay*dt



        posicionActualX = posicionActualX + vx*dt
        posicionActualY = posicionActualY + vy*dt
        conjuntoDeX.append(posicionActualX)
        conjuntoDeY.append(posicionActualY)

        
    
    plt.plot(conjuntoDeX,conjuntoDeY)
    plt.title("Posicion y(x) sin resistencia al aire, con Método de Euler")
    plt.xlabel("Distancia x")
    plt.ylabel("Altura y")
    plt.show()




def parteC(v0,theta):

    #sin Euler
    tiempoDeVuelo = 2*v0*np.sin(np.radians(theta))/g
    tiempoVar = np.linspace(0,tiempoDeVuelo,100) #crea un array de 100 intervalos regulares entre 0 y tiempoDeVuelo

    PosicionEnX = v0*np.cos(np.radians(theta))*tiempoVar + 0
    PosicionEnY = -(g)*tiempoVar*tiempoVar/2 + v0*np.sin(np.radians(theta))*tiempoVar + 0


    #con Euler, dt=0,2s
    posicionActualX = 0
    posicionActualY = 0
    vx=v0*np.cos(np.radians(theta))
    vy=v0*np.sin(np.radians(theta))
    ay=-g #const
    ax=0 #const
    conjuntoDeX=[]
    conjuntoDeY=[]

    
    
    while(posicionActualY>=0):
        vx = vx + ax*0.2
        vy= vy + ay*0.2



        posicionActualX = posicionActualX + vx*0.2
        posicionActualY = posicionActualY + vy*0.2
        conjuntoDeX.append(posicionActualX)
        conjuntoDeY.append(posicionActualY)



    #con Euler, dt=0,001s
    posicionActualX2 = 0
    posicionActualY2 = 0
    vx2=v0*np.cos(np.radians(theta))
    vy2=v0*np.sin(np.radians(theta))
    ay=-g #const
    ax=0 #const
    conjuntoDeX2=[]
    conjuntoDeY2=[]

    
    
    while(posicionActualY2>=0):
        vx2 = vx2 + ax*0.001
        vy2= vy2 + ay*0.001



        posicionActualX2 = posicionActualX2 + vx2*0.001
        posicionActualY2 = posicionActualY2 + vy2*0.001
        conjuntoDeX2.append(posicionActualX2)
        conjuntoDeY2.append(posicionActualY2)






    plt.plot(PosicionEnX,PosicionEnY)
    plt.plot(conjuntoDeX,conjuntoDeY)
    plt.plot(conjuntoDeX2,conjuntoDeY2)

    plt.title("Parte c")
    plt.xlabel("Distancia x")
    plt.ylabel("Altura y")
    plt.show()


parteC(50,30)



