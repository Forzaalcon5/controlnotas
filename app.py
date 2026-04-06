from flask import Flask, render_template,request,redirect,session
from database import conectar
from database import obtenerusuarios
app = Flask(__name__)

app.secret_key = "666666"
@app.route("/",methods=["GET","POST"])
def login():

    #Verificar si el formulario fue enviado 
    if request.method == "POST":
        #Capturar los datos del formulario

        username = request.form["correo"]
        password = request.form["contrasena"]
        
        usuario = obtenerusuarios(username)
        
        #Verificar si existe 
        if usuario:

           if usuario["password"] == password:
               
               #Crear sesion del usuario
               session["username"] = usuario["username"]
               session["rol"] = usuario["rol"]
               
               return redirect("/dashprincipal")
           else:
               return "Contraseña incorrecta"
        else:
            return "Usuario no existe"
        
           
    return render_template("login.html")
 
if __name__ == "__main__":
    app.run(debug=True)
    