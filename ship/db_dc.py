__all__ = ['Album', 'Artist', 'Cat', 'Customer', 'Dog', 'Employee', 'Genre', 'Invoice', 'Invoice_Line', 'Job', 'Media_Type', 'Playlist', 'Playlist_Track', 'T', 'Toy', 'Track']
from fastcore.xtras import nullable_dc
from decimal import Decimal
from datetime import datetime
@nullable_dc
class Album:
    album_id: int | None
    title: str | None
    artist_id: int | None
@nullable_dc
class Artist:
    artist_id: int | None
    name: str | None
@nullable_dc
class Cat:
    id: int | None
    name: str | None
    weight: float | None
    uid: int | None
@nullable_dc
class Customer:
    customer_id: int | None
    first_name: str | None
    last_name: str | None
    company: str | None
    address: str | None
    city: str | None
    state: str | None
    country: str | None
    postal_code: str | None
    phone: str | None
    fax: str | None
    email: str | None
    support_rep_id: int | None
@nullable_dc
class Dog:
    id: int | None
    name: str | None
    age: int | None
@nullable_dc
class Employee:
    employee_id: int | None
    last_name: str | None
    first_name: str | None
    title: str | None
    reports_to: int | None
    birth_date: datetime | None
    hire_date: datetime | None
    address: str | None
    city: str | None
    state: str | None
    country: str | None
    postal_code: str | None
    phone: str | None
    fax: str | None
    email: str | None
@nullable_dc
class Genre:
    genre_id: int | None
    name: str | None
@nullable_dc
class Invoice:
    invoice_id: int | None
    customer_id: int | None
    invoice_date: datetime | None
    billing_address: str | None
    billing_city: str | None
    billing_state: str | None
    billing_country: str | None
    billing_postal_code: str | None
    total: Decimal | None
@nullable_dc
class Invoice_Line:
    invoice_line_id: int | None
    invoice_id: int | None
    track_id: int | None
    unit_price: Decimal | None
    quantity: int | None
@nullable_dc
class Job:
    id: int | None
    payload: str | None
    status: str | None
@nullable_dc
class Media_Type:
    media_type_id: int | None
    name: str | None
@nullable_dc
class Playlist:
    playlist_id: int | None
    name: str | None
@nullable_dc
class Playlist_Track:
    playlist_id: int | None
    track_id: int | None
@nullable_dc
class T:
    id: int | None
    name: str | None
@nullable_dc
class Toy:
    id: int | None
    name: str | None
    dog_id: int | None
@nullable_dc
class Track:
    track_id: int | None
    name: str | None
    album_id: int | None
    media_type_id: int | None
    genre_id: int | None
    composer: str | None
    milliseconds: int | None
    bytes: int | None
    unit_price: Decimal | None
