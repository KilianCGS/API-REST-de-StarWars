from app import db, app, User, Character, Place

with app.app_context():
    # Usuario
    user = User(username="luke", firstname="Luke",
                lastname="Skywalker", email="luke@starwars.com")
    db.session.add(user)

    # Personajes
    c1 = Character(name="Luke Skywalker", race="Human",
                   quote="May the Force be with you")
    c2 = Character(name="Darth Vader", race="Sith", quote="I am your father")
    db.session.add_all([c1, c2])

    # Planetas
    p1 = Place(name="Tatooine", description="Desert planet",
               quote="Mos Eisley spaceport")
    p2 = Place(name="Alderaan", description="Destroyed planet",
               quote="Peaceful world")
    db.session.add_all([p1, p2])

    # Guardar cambios
    db.session.commit()

print("Datos de prueba creados correctamente")
