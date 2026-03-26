# Operadores

# Aritmeticos:

# + sumar
# - restar
# * multiplicar
# / dividir
# // para dividir entero (floor division) 
# % modulo (modulus)
# ** exponentación
#


#ejemplo:

#a=5
#b=4
#c=a%b
#print(c)

# print(c) / te va a dar decimal 

# 1.25 si vos pones print(type(c))
#la respuesta va a se un float

#pero si un resultado te da un nnumero entero te lo pone como int
#IMPORTANTE 
# la division te da un flotante


#-------------------------------------------------------------------------

# Operadores de asignación:

# el igual (=) para asignar una variable

# x=10 asignamos otro valor 
#x= 15 
# print(x) / la rspuesta va a ser 15 porq agarra el ultimo valor

# ahora vamos a una sumaroria para ir agregandole al valor base
# ej:

# x=5
#sumatorio=4

# x += sumatorio / me va a dar 9
# x += sumatorio / me va a dar 13
# x += sumatorio / me va a dar 17
# x += sumatorio / me va a dar 21

# osea es una sumatoria 
#si yo le cambio la variable a x y a sumaorio 
# el resultado me lo cambia

# asi como += (mas igual) se puede usar=

# x *= (hacer multiplicaciones seriadas)
# x /= (hacer divisiones seriadas) te da flotante
# x //= lo mismo pero da int
# x **= (exponenciales seriadas)

#-----------------------------------------------------------------------------

# OPERADORES DE COMPARACIÓN = responden true o false

# == (DOBLE IGUALDAD)/ Comparamos Igualdad

# x=5
# y=4

#print(x==y)
#respuesta : FALSE

#NEGACIÓN 
# != (ES DISTINTO)

# MAYOR O IGUAL - MENOR

# < mayor
# > menor
# <= menor o igual
# >= mayor o igual


#-------------------------------------------------------

# OPERADORES LOGICOS

# and nos va a devolver verdadero si ambos son verdaderos
# or  una u otra es verdadero
# nont(negación) nos devuelve el opuesto

# EJEMPLO 
# x= 5
# boleano= x>3 and x< 10

# RESPUESTA ES TRUE PORQUE EL 5 ESTA ENTRE LAS VARIABLES

# EJEMPLO 
# x= 15
# boleano= x>3 and x< 10

# RESPUESTA FALSE PORQ CO CUMPLE LAS DOS CONDICIONES DEL AND


# SI EN VEZ DEL AND PONGO EL OR :

# LA RESPUESTA VA A SER TRUE PORQ CUMPLE UNA CONDICIÓN

# EL NOT CASO ESPECIAL
# EN LOS CASOS NUMERICOS 

# NOT==!

#EJEMPLO#
# x= 50
# boleano= not x==0 (50 es distinto de 0)
# boleano= != 0 

# SE PUEDE NEGAR ALGO MAS COMPLEJO

# X= 0
# Y= 5

# a = x>y false
# b = y>x true

# boleano= not(a and b) 

# RESPUESTA:

# a y b es falso pero como dice not termina siendo verdadero

#--------------------------------------- 

# OPERADORES DE IDENTIDAD :

# is
# is not

# ejemplo:
# x = 5
# b = 5

# boleano = x is b (es lo mismo que poner (==))

# print(boleano)

# RESPUUESTA 

# TRUE


# TAMBIÉN SE PUEDE HACER CON TEXTOS

# NEGAR:

#IS NOT - == - NOT

#----------------------------------------------------
 
#OPERADORES DE PERTENENCIA 

# IN
# NOT IN

#EJEMPLO:

# texto= "en este texto pondrémos algunas tecnologías: python,R, Django y Tensorflow"

#print("Django" in texto) / Django esta en el texto?


#RESPUESTA:

# TRUE

# IMPORTANTE!!!!!
# ACORDARSE DEL CASE SENSITIVE!!!

# UNA SOLUCION:
# pasarlo todo a minuscula

# EJEMPLO 

# textominuscula= texto.lower()
# abuscar= "TENSOrflow".lower()

#print(abuscar in textominuscula)