edad = 17
altura = 1.78
nombre = "Rodrigo"
es_estudiante = True
materias = ["Informática, Matemáticas, Psicologia, inglés, Educación Física"] 
print("🧑‍💻 información del usuario")
print(f"Nombre: {nombre} 👨‍🎓 (tipo: {type(nombre)})")
print(f"Edad: {edad} 🎂 (tipo: {type(edad)})")
print(f"Altura: {altura} 📏 (tipo: {type(altura)})")
print(f"¿Es estudiante?: {es_estudiante} 🎒 (tipo: {type(es_estudiante)})")
print(f"Materias: {materias} 📚 (tipo: {type(materias)})")
print("-" * 40)
ciudad = input("🏙️ Ingresa tu ciudad")
calificación = float(input("🖋️ Ingresa tu calificación promedio: "))
print(f"Ciudad: {ciudad} 🏙️ (tipo: {type(ciudad)})")
print(f"Calificación promedio: {calificación} 🖋️ (tipo: {type(calificación)})")
print("-" * 40)
nueva_edad = edad + 1
print("El próximo año tendrás {nueva_edad} años 🎊")
presentación = nombre + "vive en" + ciudad
print(f"Presentación: {presentación}🌐")
materias.append("Programación")
print(f"Materias actualizadas: {materias}💻")
print("-" * 40)
print("✅¡Fin del programa! Recuerda que los tipos de datos son la base de la programación en Python. 🐍")
