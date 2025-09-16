from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'user'

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean(), nullable=False)

    def serialize(self):
        return {
            "id": self.id,
            "email": self.email,
            # do not serialize the password, it's a security breach
        }

class People(db.Model):
    __tablename__ = 'people'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    gender: Mapped[str] = mapped_column(String(10), nullable=False)
    height: Mapped[int] = mapped_column(nullable=False)
    mass: Mapped[int] = mapped_column(nullable=False)
    planet_id: Mapped[int] = mapped_column(ForeignKey('planets.id'), nullable=False)
    url: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)

    planet: Mapped['Planets'] = relationship(back_populates='residents')
    favorite_items: Mapped[list['FavoriteItems']] = relationship(back_populates='people')

    def serialize(self):
        return {
            'id': self.id,
            'name': self.name,
            'gender': self.gender,
            'height': self.height,
            'mass': self.mass,
            'planet_id': self.planet_id,
            'url': self.url
        }

class Planets(db.Model):
    __tablename__ = 'planets'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    diameter: Mapped[int] = mapped_column(nullable=False)
    climate: Mapped[str] = mapped_column(String(50), nullable=False)
    terrain: Mapped[str] = mapped_column(String(50), nullable=False)
    population: Mapped[int] = mapped_column(nullable=False)
    url: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)

    residents: Mapped[list['People']] = relationship(back_populates='planet')
    favorite_item: Mapped[list['FavoriteItems']] = relationship(back_populates='planet')

    def serialize(self):
        return {
            'id': self.id,
            'name': self.name,
            'diameter': self.diameter,
            'climate': self.climate,
            'terrain': self.terrain,
            'population': self.population,
            'url': self.url
        }

class Users(db.Model):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(primary_key=True)
    user_name: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    email: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    password: Mapped[str] = mapped_column(String(50), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    favorites: Mapped[list['FavoriteItems']] = relationship(back_populates='user')

    def serialize(self):
        return {
            'id': self.id,
            'user_name': self.user_name,
            'email': self.email,
            'is_active': self.is_active
        }

class FavoriteItems(db.Model):
    __tablename__ = 'favorite_items'

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'), nullable=False)
    planet_id: Mapped[int | None] = mapped_column(ForeignKey('planets.id'))
    people_id: Mapped[int | None] = mapped_column(ForeignKey('people.id'))

    user: Mapped['Users'] = relationship(back_populates='favorites')
    planet: Mapped['Planets'] = relationship(back_populates='favorite_item')
    people: Mapped['People'] = relationship(back_populates='favorite_items')

    def serialize(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'planet_id': self.planet_id,
            'people_id': self.people_id,
            'user': self.user.serialize() if self.user else None,
            'planet': self.planet.serialize() if self.planet else None,
            'people': self.people.serialize() if self.people else None
        }
