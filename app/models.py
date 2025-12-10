from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

class Product(Base):
    __tablename__ = "products"

    id = Column(String, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String)
    price = Column(Float)
    image_url = Column(String)
    category = Column(String)

    reviews = relationship("Review", back_populates="product")

class Review(Base):
    __tablename__ = "reviews"

    id = Column(String, primary_key=True, index=True)
    text = Column(String)
    rating = Column(Integer)
    user_id = Column(String, nullable=True)
    product_id = Column(String, ForeignKey("products.id"))
    timestamp = Column(String, nullable=True)

    product = relationship("Product", back_populates="reviews")
