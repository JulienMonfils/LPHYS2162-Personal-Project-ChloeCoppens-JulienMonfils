import numpy as np
from matplotlib import pyplot as plt
from scipy.optimize import fsolve
from scipy.integrate import odeint
import math
##################
##### Part 1 #####
##################


def makeFig1A():

    ####### Figure 1 #######

    lambda1 = -0.88 #W/m2K
    ac = -0.035
    am = 0.03
    ah = 0.058
    T0 = 287 #K
    F2x = 3.71 #Wm-2
    aList = [-0.035, 0.03, 0.058]
    deltaT = np.linspace(285, 297, 200) - T0
    fig = plt.figure('fig1A')
    colors = ["b", "g", "r"]
    index = 0
    for a in aList:
        plt.plot(deltaT + T0, F2x + lambda1 * deltaT + a * deltaT*deltaT, label ="a = " + str(a) + r" $Wm^{-2}K^{-2}$", color = colors[index])
        index = index + 1
    plt.plot(deltaT + T0, np.full(deltaT.shape, 0), color = "black")
    plt.plot(deltaT + T0, F2x + lambda1 * (deltaT), "--", color = "black")
    plt.ylabel(r"Net TOA energy flux $N(W/m^2)$")
    plt.xlabel(r"Temperature T(K)")
    plt.ylim(-2, 8)
    plt.xlim(285, 297)
    plt.legend()
    plt.grid()
    plt.tight_layout()
    plt.savefig("fig1A.pdf")
    plt.show()



def makeFig1d():
    a2 = 0.058 # W/Km2
    F2x = 3.71 #Wm-2
    T0 = 287 #K
    lambda2 = -1.28
    F4x = F2x*np.log(4)/np.log(2)

    T = np.linspace(286, 300, 200)
    plt.figure("fig1D")
    plt.plot(T, F2x + lambda2*(T - T0) + a2 * (T - T0)**2, "-", color = "blue", label = "2xCO2 quad")
    plt.plot(T, F2x + lambda2*(T - T0), "--", color = "blue", label = "2xCO2 lin")
    plt.plot(T, F4x + lambda2*(T - T0) + a2 * (T - T0)**2, "-", color = "red", label = "4xCO2 quad")
    plt.plot(T, F4x + lambda2*(T - T0), "--", color = "red", label = "4xCO2 lin")
    
    plt.plot(T, np.full(T.shape, 0), color = "black")
    plt.xlim(286, 300)
    plt.ylim(-10, 20)
    plt.ylabel(r"Net TOA energy flux $N(W/m^2)$")
    plt.xlabel(r"Temperature T(K)")

    plt.grid()
    plt.legend()
    plt.tight_layout()
    plt.savefig("fig1D.pdf")
    plt.show()



# Old version
# def makeFig2A():
#     plt.figure()
#     lambdaList = [-1.78, -1.17, -0.79, 0]
#     # lambdaList = [-1.17, -0.79, 0]
#     a = np.linspace(-0.1, 0.1, 200)
#     F = 3.71
#     aRunaway = np.zeros(len(lambdaList))
#     TRunaway = np.zeros(len(lambdaList))
    
#     runawayPointsIndex = np.zeros(len(lambdaList))
#     for i in range(len(lambdaList)):
#         sol = np.zeros(len(a))
#         for j in range(len(sol)):
#             func = lambda T : F + lambdaList[i]*T + a[j]*T*T
#             sol[j] = fsolve(func, 2)
        
#         grad = np.gradient(sol)
#         for j in range(len(grad)):
#             if grad[j] <= 0:
#                 runawayPointsIndex[i] = j - 1
#                 break
#         index = a[int(runawayPointsIndex[i])]
#         value = sol[int(runawayPointsIndex[i])]
#         TRunaway[i] = value
#         aRunaway[i] = index
#         # print(index, value)
#         plt.plot(a[:int(runawayPointsIndex[i]) + 1], sol[:int(runawayPointsIndex[i]) + 1], label = "lambda = " + str(lambdaList[i]))
#         plt.plot(index, value, "o")

#     plt.xlim(-0.1, 0.1)
#     plt.ylim(0, 10)
#     plt.xlabel(r"$a(W/m^2/K^2)$")
#     plt.ylabel(r"$\Delta T_{2x}(K)$")
#     plt.grid()
#     plt.legend()
#     plt.tight_layout()
#     plt.savefig("fig2A.pdf")
#     plt.show()

def makefig2A():
    lambda_max = -0.79
    lambda_mean = -1.17
    lambda_min = -1.78

    lambda0 = 0

    a = np.linspace(-0.1, 10, 200)

    #formule : − F = 𝜆ΔT + aΔT2 et Fn = log2(n)*3.71

    F2 = math.log2(2)*3.71 #= F_x2

    a_0 = (-F2 - lambda0*a)/a**2
    a_max = (-F2 - lambda_max*a)/a**2
    a_mean = (-F2 - lambda_mean*a)/a**2
    a_min = (-F2 - lambda_min*a)/a**2

    plt.plot(a_max, a, color = 'purple', label = r'lambda = - 0.79 $W/m^2/K$')
    plt.plot(a_mean, a, color = 'green', label = r'lambda = - 1.17 $W/m^2/K$')
    plt.plot(a_min, a, color = 'yellow', label = r'lambda = - 1.78 $W/m^2/K$')
    plt.plot(a_0, a, color = 'black', label = r'lambda = 0 $W/m^2/K$')
    plt.xlabel(r'Feedback temperature dependance coefficient a $[W/m^2/K^2]$')
    plt.ylabel(r'Equilibrium temperature variation $ΔT_{2x}$ [K]')
    plt.title('2xCO2')
    plt.legend(loc= 'lower left', fontsize = 7)
    plt.xlim(-0.10, 0.10)
    plt.ylim(0,10)
    plt.grid()
    plt.savefig("fig2A.pdf")
    plt.show()

def makeFig2B():
    lambda_max = -0.79
    lambda_mean = -1.17
    lambda_min = -1.78

    lambda0 = 0
    F4 = math.log2(4)*3.71 #=F_x4

    a4 = np.linspace(-0.1, 20, 200)


    a4_max = (-F4 - lambda_max*a4)/a4**2
    a4_mean = (-F4 - lambda_mean*a4)/a4**2
    a4_min = (-F4 - lambda_min*a4)/a4**2
    a4_0 = (-F4 - lambda0*a4)/a4**2

    plt.plot(a4_max, a4, color = 'purple', label = r'lambda max = -0.79 $W/m^2/K$')
    plt.plot(a4_mean, a4, color = 'green', label = r'lambda mean = -1.17 $W/m^2/K$')
    plt.plot(a4_min, a4, color = 'yellow', label = r'lambda min = -1.78 $W/m^2/K$')
    plt.plot(a4_0, a4, color = 'black', label = r'lambda = 0 $W/m^2/K$')

    plt.xlabel(r'Feedback temperature dependance coefficient a $[W/m^2/K^2]$')
    plt.ylabel(r'Equilibrium temperature variation $ΔT_{4x} $[K]')
    plt.title('4xCO2')
    plt.legend(loc = 'lower right', fontsize = 7)
    plt.xlim(-0.10, 0.10)
    plt.ylim(0,20)
    plt.grid()
    plt.savefig("fig2B.pdf")
    plt.show()

def funcODEQuad(T, t, F):
    C = 8.36 * 10**8 # j/Km2
    lmbda = -0.88
    alpha = 0.03    
    return (F + lmbda*T + alpha * lmbda*T*T)/C

def makeIntegrationPlotQuad():

    Flist = [0, 1, 2, 3]
    for i in range(len(Flist)):
        T0 = 0
        t = np.linspace(0, 200* 365*24*60*60, 500)
        sol = odeint(funcODEQuad, T0, t, args=tuple([Flist[i]]))
        #TODO : plot the solution of the solution for the good time range
    
        plt.plot(t/(365*24*60*60), sol, label = "F = " + str(Flist[i]) + r" $W/m^2$")
    plt.legend()
    plt.xlabel(r"Time [years]")
    plt.ylabel(r"Temperature variation $\Delta T [K]$")
    plt.grid()
    plt.tight_layout()
    plt.savefig("integrationPlotQuadPart1.pdf")
    plt.show()

##################
##### Part 2 #####
##################

#### Without noise 

def funcODE(T, t, F):
    C = 8.36 * 10**8 # j/Km2
    lmbda = -0.79
    alpha = 0.03
    beta = -4*10**(-6)
    
    return (F + lmbda*T + alpha * lmbda*T*T + beta * T**5)/C


def makeIntegrationPlot():

    Flist = [0, 1, 2, 3, 5]
    for i in range(len(Flist)):
        T0 = 0
        t = np.linspace(0, 10e9, 500)
        sol = odeint(funcODE, T0, t, args=tuple([Flist[i]]))
        #TODO : plot the solution of the solution for the good time range
    
        plt.plot(t/(365*24*60*60), sol, label = "F = " + str(Flist[i]) + r" $W/m^2$")
    plt.legend()
    plt.xlabel(r"Time [years]")
    plt.ylabel(r"Temperature variation $\Delta T [K]$")
    plt.grid()
    plt.tight_layout()
    plt.savefig("IntegrationPlotPart2.pdf")
    plt.show()

#### With noise 

def funcODEStocha(T, F, lmbda, alpha, beta, C):
    return (F + lmbda*T + alpha *T**2 + beta * T**5)/C


def eulerExpliciteStocha(Fvalues, saveparth):
    for F in Fvalues : 
        alpha = 0.058
        lmbda = -0.88
        beta = -4*10**(-6)
        C = 8.36 * 10 ** 8 

        Nyears = 5000
        dYears = 0.5

        Nseconds = Nyears * 365 * 24 * 60 * 60
        dt = dYears  * 365 * 24 * 60 * 60

        t = np.arange(0,Nseconds,dt)
        solution = np.zeros(len(t))


        for i in range(1, len(solution)):
            solution[i] = solution[i-1] + dt*funcODEStocha(solution[i-1], F, lmbda, alpha, beta, C)  + dt*np.random.normal(0, 0.15)/C

        plt.plot(t/(365*24*60*60), solution, label = "F = " + str(F) + r" $W/m^2$")
    plt.legend()
    plt.grid()
    plt.xlabel(r"Time [years]")
    plt.ylabel(r"Temperature variation $\Delta T [k]$")
    plt.tight_layout()
    plt.savefig(saveparth)
    plt.show()


def ensembleSImulations(F = 2, n = 100, Nyears = 200):
    alpha = 0.058   
    lmbda = -0.88
    beta = -4*10**(-6)
    C = 8.36 * 10 ** 8 

    Nyears = Nyears
    dYears = 0.5

    Nseconds = Nyears * 365 * 24 * 60 * 60
    dt = dYears  * 365 * 24 * 60 * 60
    t = np.arange(0,Nseconds,dt)
    mean = np.zeros(len(t))
    for i in range(n):
        solution = np.zeros(len(t))
        for i in range(1, len(solution)):
            solution[i] = solution[i-1] + dt*funcODEStocha(solution[i-1], F, lmbda, alpha, beta, C)  + dt*np.random.normal(0, 0.15)/C
        mean = mean + solution
        plt.plot(t/(365*24*60*60), solution, color = "grey")
    mean = mean / n
    plt.plot(t/(365*24*60*60), solution, color = "grey", label = "ensemble of solutions")
    plt.plot(t/(365*24*60*60), mean, label = "mean solution", color = "red")
    plt.grid()
    plt.ylim(0, None)
    plt.xlim(0, None)
    plt.xlabel(r"Time [years]")
    plt.ylabel(r"Temperature variation $\Delta T [k]$")
    plt.legend()
    plt.tight_layout()
    plt.savefig("EnsembleSolutionsStochaF" + str(F) + ".png")
    plt.show()
##### Part 1 #####

# makeFig1A()
# makeFig1d()
# makefig2A()
# makeFig2B()
# makeIntegrationPlotQuad()
###### Part 2 #####
# makeIntegrationPlot()
# eulerExpliciteStocha([0, 2, 3.7], "integrationPlotStochaPart2.pdf")
# eulerExpliciteStocha([3.45, 3.5], "integrationPlotStochaTwoValuesPart2.pdf")

ensembleSImulations(3, 500, Nyears=200)
# ensembleSImulations(3.45, 500, Nyears=5000)
# ensembleSImulations(3.51, 50, Nyears=5000)
