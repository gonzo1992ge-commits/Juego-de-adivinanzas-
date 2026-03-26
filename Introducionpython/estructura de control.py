# ESTRUCTURAS DE CONTROL:

# una estructura de control en python es un bloque de codigo que permite controlar el flujo 
# de ejecucion de un programa.Estas estructuras determinan que instrucciones se ejecutarán y en que orden.
# basandose en condiciones especificas.

# ESTRUCTURA DE DECISIÓN: permite ejecutar cierto bloque de código si se cumple una condición.
# de lo contrario se ejecuta otro bloque de codigo.

# BUCLES (LOOPS): permite ejecutar un bloque de código repetidamente mientras se cumpla una condición
# o hasta que una condición se vuelva falsa.

# ESTRUCTURAS DE CONTROL DE EXCEPCIONES: permite manejar errores y exepcion en un programa, controlando
# como se maneja los errores cuando ocurren durante la ejecución.

#------------------------------------------------------------
#CONDICIONALES:

# if condicion_1
#codigo a ejecutar si la condicion_1 es verdadera


# elif condicion_2
# codigo a ejecutar si la condicion_2 es verdadera


#else
#codigo a ejecutar si ninguna de las condiciones es verdadera

#-------------------------------------------------------------------------

# CONDICIONALES TERNARIAS:

# forma concisa de expresar una estructura condicional en una sola linea.

# se utiliza para asignar valores a una variable en función de una condición.

#EJEMPLO:

# valor_si_condicion_verdadera if condicion else valor_si_condicion_falsa

# Ejemplo:

# x= 10

# resultado= "positivo" if x>0 else "negativo"

#--------------------------------------------------------------------

# BUCLES(LOOPS)

# los bucles en python son estructuras de control que permiten ejecutar repetidamente un bloque de codigo mientras 
# se cumple una condicion o hasta que la condición se vuelva verdadera.

# EJEMPLO:

# BUCLE WHILE

     #   WHILE CONDICION:
                       
                      # codigo a ejecutar mientras la condición sea verdadera

 
# BUCLE FOR:
        
#     for indice in range (cantidad)    

       # codigo a ejecutar en cada interacción


# MANEJOS DE EXEPCIONES:  Permite manejar errores y exepciones que puedan ocurrir durante la ejecucion de un programa.


 # TRY:
     # codigo que puede generar una exepción.
 
 # exept tipodeexepcion as nombre_variable
        # codigo para manejar la exepción 

 # finally:
      # codigo q siempre se ejecuta, OPCIONAL.



# PALABRAS CLAVES: forman parte del conjunto de herramientas que python prporciona para controlar el flujo de ejecución y la lógica del programa.
 
 # BREAK:  ( termina la ejecucion del bloque actual y continua con la siguiente instruccion fuera del bucle )
           # for i in range(5):
                  # if i== 3;
                         # break
                     # print(i) / la respuesta: 0,1,2
  
  # CONTINUE:(salta elbucle)
      
           # for i in range(5):
     
               # if i==3;

                     # continue
               # print(i)/ la respuesta es 0,1,2,4

 # PASS:( una instruccion sintactica que todavia no se tiene, no definimos todavia que poner, ponemos la palabra pass para que se ejecute el programa mientras vemos qe ponemos  )

     # x= 10
        # if x>5;
             # pass / o hace nada, solo sirve como marcador de posición 

 # else:
      # print("x es menor o igal a 5")


  
 # Estructura de control condionales
 #  
#x= 10
#if x>0:#
 #     print("x es un número positivo")
#elif x<0:
 #   print("x es un número negativo")
#else:
# print("x es igual a 0")
   

# nota a tener en cuenta cuando termines se marca dos puntos 
# hay q fijarse q el bloque de codigo o identación

# si ltanto la del if como la del elif fuesen positivo en el ejemplo anterior 
# solo te va a marcar positivo la del if

# Ejemplo:

# queremos viajar internacionalmente


# visa= True

# pasaporte= True


# if visa and pasaporte:
#     print("puede ingresar a cualquier país")
# elif pasaporte and not visa:
#     print("puedes ingresar sólo a los países que no requieren visa")
# else:
#     print("debes conseguir la documentación antes de poder viajar")
 

# windows + space
      # ctrl + / (bloquea todo)


# OTRO EEJEMPLO:

# edad = 65

# if edad < 18 or edad > 60:
#      if  edad < 18:
#           print("no tines la edad suficiente para entrar a la disco")
#      else:
#            print("por una cuestión de seguridad no se permite ingreso a mayores de 60 años")
           
# elif edad > 18 and edad < 60:
#     print("puedes ingresar a la disco")



  
#_____________________________________________

#BUCLES
 # WHILE:

# contador = 0

# while contador < 5:
#      print("el contador es: ", contador)
#      contador += 1

#  la respuesta que da la terminal es 0 , 1, 2, 3, 4
# si yo el contador += 1 lo pongo antes que el print , la respuesta empieza del 1,2,3,4 porq aparece antes.
# si por fuera de la estructura pongo print(contador), me va a dar 5, porq # while contador < 5:
#      print("el contador es: ", contador) llega a 4 , despues dice contador += 1 , se sumo el 1 para llegar a cinco 

# contador = 0
# limite = 5
# sumatoria = 0

# while contador <= limite:
#  sumatoria += contador
#  contador += 1

# print("la suma de los números hasta:",limite,"es:",sumatoria)

# la respuesta te da 15 porq va a sumar los numeros seguidos del 0 hasta el 5


# ------------------------------------------------

# BUCLE FOR

#for i in range(1,5):  ("i" lo usamos como variable)
#    print(i) 

# por cada vez que recorrra el numero hasta el 5
# lo hara asignando esta variable

# si yo pongo

#for i in range(1,11): el 11 no esta incluido 
#    print(i) 

##for i in range(0,11,2):  comienza en el 0(cero) pero va de a dos en dos hasta el 10 porq el 11 no esta incluido
#    print(i) 

# podemos usar el if 

#for i in range(1,10,2):  
#    if i==2:
# print("paso por el numero 2") cumple la condicion si pasa por el numero dos

# -----------------------------------------------------------

# MANEJO DE RRORES:

# TRY, EXEPT, FINALLY

# a= 10
# b= 0
# c= a/b

#print(c) / salta erro no se puede dividir por cero

# como hacemos para seguir sin q el codigo falle

#a= 10
# b= 0

# try:/(intenta q de el resultado)
     # resultado= a/b
     #print(resultado)

#escept zerodivisionerror:/(poner el error que dio, el q marca python porq no se pudo)
     #print("no se puede dividir por cero")


# finally://(se ejecuta ya sea que sea exitoso o no)
     #print("hola mi nombre es sergio y quiero q salga este mensaje a pesar de los errores")


