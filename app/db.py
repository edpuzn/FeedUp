from typing import List
from app.schemas import Product, Review

PRODUCTS = [
    Product(
        id="p1", 
        name="UltraNoise Cancelling Headphones", 
        description="Premium wireless headphones with active noise cancellation and 30h battery life.", 
        price=299.99, 
        image_url="https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500&q=80",
        category="Electronics"
    ),
    Product(
        id="p2", 
        name="ErgoMaster Office Chair", 
        description="Ergonomic mesh chair with lumbar support.", 
        price=199.50, 
        image_url="https://images.unsplash.com/photo-1688578736465-b1a97d9ce459?w=500&q=80",
        category="Furniture"
    ),
    Product(
        id="p3", 
        name="SleekFit Smartwatch", 
        description="Fitness tracker with heart rate monitor, GPS, and sleep tracking.", 
        price=129.00, 
        image_url="https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500&q=80",
        category="Electronics"
    ),
    Product(
        id="p4", 
        name="RetroMechanical Keyboard", 
        description="Typewriter-style mechanical keyboard with RGB backlighting.", 
        price=89.99, 
        image_url="https://images.unsplash.com/photo-1595225476474-87563907a212?w=500&q=80",
        category="Electronics"
    ),
    Product(
        id="p5", 
        name="Zenith Yoga Mat", 
        description="Extra thick non-slip yoga mat made from eco-friendly materials.", 
        price=45.00, 
        image_url="https://images.unsplash.com/photo-1601925260368-ae2f83cf8b7f?w=500&q=80",
        category="Fitness"
    ),
    Product(
        id="p6", 
        name="Lumina Smart Hub", 
        description="Voice-controlled smart home hub with built-in speaker and display.", 
        price=149.99, 
        image_url="https://images.unsplash.com/photo-1558089687-f282ffcbc126?w=500&q=80",
        category="Smart Home"
    ),
    Product(
        id="p7", 
        name="SpeedDemon Gaming Mouse", 
        description="High-precision gaming mouse with adjustable DPI and RGB lighting.", 
        price=59.99, 
        image_url="https://images.unsplash.com/photo-1527814050087-3793815479db?w=500&q=80",
        category="Electronics"
    )
]

REVIEWS = {}

# P1: High Quality, Low Risk
REVIEWS["p1"] = [
    Review(id="r101", text="Sound quality is incredible, best headphones I've owned.", rating=5, product_id="p1", user_id="u1"),
    Review(id="r102", text="Battery life actually lasts as advertised. Very comfortable.", rating=5, product_id="p1", user_id="u2"),
    Review(id="r103", text="Noise cancellation blocks out everything. Love them.", rating=5, product_id="p1", user_id="u3"),
    Review(id="r104", text="A bit pricey but worth it.", rating=4, product_id="p1", user_id="u4"),
]

# P2: Quality Control Issues, Medium Risk
REVIEWS["p2"] = [
    Review(id="r201", text="Chair is okay but the wheels are stiff.", rating=3, product_id="p2", user_id="u5"),
    Review(id="r202", text="Back support snapped after two weeks. Terrible build quality.", rating=1, product_id="p2", user_id="u6"),
    Review(id="r203", text="Comfortable at first but mesh started sagging.", rating=2, product_id="p2", user_id="u7"),
    Review(id="r204", text="Good for the price, easy to assemble.", rating=4, product_id="p2", user_id="u8"),
    Review(id="r205", text="Back support snapped after two weeks. Terrible build quality.", rating=1, product_id="p2", user_id="u9"), # Duplicate anomaly
]

# P3: Fake Reviews / High Risk
REVIEWS["p3"] = [
    Review(id="r301", text="Best watch ever! Buying more for friends!", rating=5, product_id="p3", user_id="u10"),
    Review(id="r302", text="Best watch ever! Buying more for friends!", rating=5, product_id="p3", user_id="u11"), # Duplicate
    Review(id="r303", text="Best watch ever! Buying more for friends!", rating=5, product_id="p3", user_id="u12"), # Duplicate
    Review(id="r304", text="Stopped working after a swim. Not waterproof as they claim.", rating=1, product_id="p3", user_id="u13"),
    Review(id="r305", text="Screen glitched out immediately.", rating=1, product_id="p3", user_id="u14"),
]

# P4: Mixed Reviews
REVIEWS["p4"] = [
    Review(id="r401", text="Love the clicky sound! Looks amazing on my desk.", rating=5, product_id="p4", user_id="u15"),
    Review(id="r402", text="Keys started sticking after a month. Disappointed.", rating=2, product_id="p4", user_id="u16"),
    Review(id="r403", text="Great for typing, not so good for gaming.", rating=4, product_id="p4", user_id="u17"),
]

# P5: Good Reviews
REVIEWS["p5"] = [
    Review(id="r501", text="Perfect thickness, knees don't hurt anymore.", rating=5, product_id="p5", user_id="u18"),
    Review(id="r502", text="No chemical smell which is a huge plus.", rating=5, product_id="p5", user_id="u19"),
    Review(id="r503", text="Slippery when wet, otherwise good.", rating=3, product_id="p5", user_id="u20"),
]

# P6: Connectivity Issues
REVIEWS["p6"] = [
    Review(id="r601", text="Very convenient, controls all my lights.", rating=5, product_id="p6", user_id="u21"),
    Review(id="r602", text="Keeps disconnecting from WiFi every hour. Annoying.", rating=2, product_id="p6", user_id="u22"),
    Review(id="r603", text="Screen quality is great but sound is Tinny.", rating=3, product_id="p6", user_id="u23"),
]

# P7: Great Budget Mouse
REVIEWS["p7"] = [
    Review(id="r701", text="Best mouse for the price point.", rating=5, product_id="p7", user_id="u24"),
    Review(id="r702", text="RGB lights are super bright and customizable.", rating=5, product_id="p7", user_id="u25"),
    Review(id="r703", text="Clicks feel a bit mushy after a while.", rating=3, product_id="p7", user_id="u26"),
]

from sqlalchemy.orm import Session
from app.models import Product as DBProduct, Review as DBReview

def seed_db(db: Session):
    # Check if data exists
    if db.query(DBProduct).first():
        return

    print("Seeding database...")
    
    # Add Products
    for p in PRODUCTS:
        db_product = DBProduct(
            id=p.id,
            name=p.name,
            description=p.description,
            price=p.price,
            image_url=p.image_url,
            category=p.category
        )
        db.add(db_product)
    
    # Add Reviews
    for p_id, reviews in REVIEWS.items():
        for r in reviews:
            db_review = DBReview(
                id=r.id,
                text=r.text,
                rating=r.rating,
                user_id=r.user_id,
                product_id=p_id,
                timestamp=r.timestamp
            )
            db.add(db_review)
            
    db.commit()
