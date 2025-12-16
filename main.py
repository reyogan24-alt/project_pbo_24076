class Kendaraan:
def __init__(self, merk):
self.merk = merk


def info(self):
print(f"Merk kendaraan: {self.merk}")
from .kendaraan import Kendaraan


class Motor(Kendaraan):
def jalan(self):
print("Motor berjalan")
from kendaraan.motor import Motor


def main():
motor = Motor("Honda")
motor.info()
motor.jalan()


if __name__ == "__main__":
main()