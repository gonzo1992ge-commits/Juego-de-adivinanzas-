

#texto str
variable1= "texto"
variable2= "123456"
variable3= "texto123"

# numericas (int, float;complex)

variable4= 10
variable5= 2.5
variable6= 1j

#print(type(variable1))# <class,strg>
#print(type(int(variable2)))#<class,strg>
#print(type(variable3))#<class,strg>
#print(type(variable4))#<class,strg>
#print(type(variable5))#<class,float>
#print(type(variable6))#<class,complex>

import random

#x= random.randrange(1,10)# no incluye el 1 ni el 10

#print(x)

# te da numeros aleatorios entre el 1 y el 10

#------------------------------------------------------



#x= random.random() #entre el 0 y el 1

#print(x)

# te da numero entre el 0 y el 1 eje: 0,185

#-------------------------------------

#x= random.randint(1,10)# el 10 y el 1 estan incluidos 

#print(x)

#print(type(x))# te va aparecer int porq es entero



#-------------------------------------------------------

# algunos atajos 

# windows + espacio= cambio de idioma teclado
# shift+ alt abajo copia la oreacion
# alt + click selecciona varios cursores

#cadena de caracteres se puede hacer 

# comillas triples """hola mundo""" siver hacer salto de linea 

#ejemplo: 
# txt="""

# hola mundo

# """ # salto de linea 

#print(txt)

#cadena de caracteres

#indice ejemplo: 
# text:"hola mundo"
#print(text[0]) siempre entre el []
# devuelve el H porque es el lugar, O= 1, L:2, A=3 y el 4? es el espacio porq tambien es un caracter

#text= "hola mundo"
# print(len(text))
# el resultado es 10, numeros de caracteres 
# que estan en la variable incluye los espacios y
# los saltos de linea

#__________________________________________________________________

# otro ejemplo:
# txt:"en este texto les explicare acerca de las cadenas de caracteres
# en ingles llmadas string "#

#print("ingles" in txt )

# la terminal responde TRUE 
# tenemos que saber que este tipo de busqueda es case sensitive 
# busca la palabra especifica, igual como esta escrita#

# tambien podoemos poner print("ingles" not in txt)
# si me dice que es TRUE es porq la palabra no esta en el texto

#slicing desde un indice hasta un indice de un caracter no incluido
#txt="seguimos trabajando con strings"
#print(txt[8:18])

#respuesta: trabajand  [no incluye la letra del 18 en este caso la o]
#desde el comienzo [:8] no se pone nada en la primera parte del corchete

#por ejemplo de una palabra hasta el final sprint(txt[23:]) arranca del caracter que llego al 23 hasta el final
# tambien podemos usar numeros negativos#
#sprint(txt[-7:]) en este texto les explicare acerca de las cadenas de caracteres
# en ingles llmadas string 
#la respuesta va a ser string porq comienza del final y va contando hacia atras
#sprint(txt[-7:-1]) 
# respuesta string sin la s

#--------------------------------------

#lower es para pasar a minuscula 
#ejemplo:

# txt: "CUANDO ESCRIBO EN MAYUSCULA TODOS PIENSAN QUE ESTOY GRITANDO"

#print(txt.lower()) 
# o podemos hacerlo una variable 

#minuscula= txt.lower()
#print(minuscula)

# vamos al reves mayuscula a minuscula

# en vez de lower usamos upper()

# otro para sacar espacios AL PRINCIPIO Y AL FINAL, IMPORTANTE!!!
# txt.strip() ..... IMPORTANTE  porq sirve para que el codigo falle

#concatenar palabras:

# ej:

# a="Hola"
# b="Mundo"
# c=a+b
#  print(c)
#respuesta: Holamundo/ podemos poner un espacio al final del hola o al principio de mundo o
#sprint(a+""+b)
#c=a+""+b

# otro ejemplo de concatenar:

# text:"el contenido de este curso va a durar: "
#horas=10
#concatenado= txt + horas
#print(concatenado)
# NO SIRVE PORQ UNO ES UN NUMERO Y EL OTRO ES TEXTO, FORMATOS DIFERENTES

# que se hace?

# o cambiamos a texto por ejemplo str(horas)
#concatenado= txt + str(horas)+" horas"

#print(concatenado)

#respuesta: el contenido de este curso va a durar: 10 horas"/ SIRVE EL CODIGO

#Sino OTRO METODO:

#   txt= "el contenido de este curso va a durar: {} " /  SE USAN LAS LLAVES
 
# horas= 10 

#print(txt.format(horas))

# respuesta: el contenido de este curso va a durar: 10 "

# otra cosa:
#horas=10
#clases=60
#txt= "el contenido de este curso va a durar: {} horas y tendra {} clases"

#print(txt.format(horas,clases))

#respuesta me lo sustituye/ el contenido de este curso va a durar: 10 horas y tendra 60 clases"

# PERO IMAGINEMOS QUE ESTA AL REVES:

#print(txt(clases,horas)) / adentro de las llaves ponemos 0 (creo) o 1(uno)
#indicando cual va primero.

# con la barra invertida \ podemos hacer escape de caracteres 

#txt= "la mejor serie que vi en mi vida es \"game of thrones"\
# print(txt)


#respuesta : la mejor serie que vi en mi vida es \"game of thrones"\

# la comilla entre barra invertida no se toma como funcion sino como texto en si

# el \n  sirve como salto de linea:

# txt= "la mejor serie que vi en mi vida es \n game of thrones"
#print(txt)

# respuesta:
#txt= "la mejor serie que vi en mi vida es 
# game of thrones  / Salto d linea

# el \t tabulado 
# dejaria un espacio 
#  "la mejor serie que vi en mi vida es      game of thrones

# METODOS DE CADENA DE CARACTERES: HAY UN ARCHIVO DESCARGABLE 
# c:\Users\Mi Equipo\Downloads\Archivo descargable_ string methods (1).png
