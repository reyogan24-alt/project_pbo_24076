# Contoh Program OOP Python – Kendaraan

Repository ini berisi contoh sederhana penggunaan **Object-Oriented Programming (OOP)** di Python dengan konsep *class*, *inheritance*, dan *method*.

## 📌 Deskripsi Program

Program ini mendemonstrasikan:
- Pembuatan class
- Pewarisan class (*inheritance*)
- Penggunaan method pada object

Contoh kasus yang digunakan adalah **kendaraan** dan **motor**.

## 🧩 Penjelasan Kode

### 1. Class Kendaraan
```python
class Kendaraan:
    def __init__(self, merk):
        self.merk = merk

    def info(self):
        print(f"Merk kendaraan: {self.merk}")
