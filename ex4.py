from abc import ABC, abstractmethod

# ==========================================
# CẤU TRÚC CÁC CLASS & OBJECT
# ==========================================

class Equipment(ABC):
    """Lớp trừu tượng định nghĩa các trang bị trong game."""
    
    @abstractmethod
    def calculate_total_damage(self) -> float:
        """Ép buộc mọi vũ khí phải tự định nghĩa công thức tính sát thương."""
        pass


class Weapon(Equipment):
    """Lớp đại diện cho Vũ khí vật lý thông thường."""
    
    def __init__(self, name: str, base_damage: int, upgrade_level: int = 0):
        self.name = name.title()  # Chuẩn hóa viết hoa chữ cái đầu
        self.base_damage = base_damage
        self.upgrade_level = upgrade_level

    def calculate_total_damage(self) -> float:
        """Sát thương tổng = base_damage + (upgrade_level * 10)"""
        return self.base_damage + (self.upgrade_level * 10)

    def __gt__(self, other) -> bool:
        """Bẫy 2: Nạp chồng toán tử > để so sánh sát thương tổng."""
        if not isinstance(other, Equipment):
            print("\n>> Lỗi: Chỉ có thể dung hợp/so sánh giữa các trang bị!")
            return False
        return self.calculate_total_damage() > other.calculate_total_damage()

    def __add__(self, other):
        """Bẫy 2: Nạp chồng toán tử + để dung hợp 2 vũ khí."""
        if not isinstance(other, Equipment):
            print("\n>> Lỗi: Chỉ có thể dung hợp/so sánh giữa các trang bị!")
            return None
        
        # Tạo tên vũ khí mới và cộng dồn các chỉ số theo yêu cầu nghiệp vụ
        new_name = f"Fusion({self.name} + {other.name})"
        new_upgrade_level = self.upgrade_level + other.upgrade_level
        
        # Lấy giá trị base_damage gốc của vũ khí thứ hai (other)
        # Chấp nhận trường hợp other có thể là Weapon hoặc MagicSword vì đều có thuộc tính base_damage
        new_base_damage = self.base_damage + getattr(other, 'base_damage', 0)
        
        # Trả về một đối tượng Weapon vật lý mới
        return Weapon(new_name, new_base_damage, new_upgrade_level)


class MagicMixin:
    """Lớp hỗ trợ (Mixin) cung cấp thuộc tính ma thuật."""
    
    def __init__(self, magic_power: int):
        self.magic_power = magic_power

    def cast_glow(self) -> str:
        return f"✨ Vũ khí đang phát ra hào quang ma thuật hệ bí ẩn! (Sức mạnh phép: {self.magic_power}) ✨"


class MagicSword(Weapon, MagicMixin):
    """Lớp Kiếm Ma Thuật áp dụng đa kế thừa (MRO)."""
    
    def __init__(self, name: str, base_damage: int, upgrade_level: int, magic_power: int):
        # Bẫy 3: Đảm bảo cơ chế MRO và phân tách thuộc tính rõ ràng
        Weapon.__init__(self, name, base_damage, upgrade_level)
        MagicMixin.__init__(self, magic_power)

    def calculate_total_damage(self) -> float:
        """Ghi đè: Sát thương tổng = Sát thương vật lý + Sức mạnh phép thuật"""
        return Weapon.calculate_total_damage(self) + self.magic_power


# ==========================================
# LOGIC NGHIỆP VỤ HỆ THỐNG
# ==========================================

def view_inventory(inventory):
    print("\n--- KHO VŨ KHÍ CỦA NGƯỜI CHƠI ---")
    if not inventory:
        print("Kho vũ khí hiện đang trống.")
        print("Vui lòng rèn vũ khí bằng Chức năng 2 hoặc Chức năng 3.")
        return

    print(f"{'STT':<5} | {'Tên vũ khí':<30} | {'Loại':<12} | {'Cấp':<5} | {'Sát thương tổng'}")
    print("-" * 75)
    for index, item in enumerate(inventory, start=1):
        type_name = item.__class__.__name__
        # Sử dụng Đa hình để gọi một hàm duy nhất cho mọi loại vũ khí
        total_dmg = item.calculate_total_damage()
        print(f"{index:<5} | {item.name:<30} | {type_name:<12} | {item.upgrade_level:<5} | {total_dmg:.0f}")


def forge_weapon(inventory):
    print("\n--- RÈN VŨ KHÍ VẬT LÝ ---")
    name = input("Nhập tên vũ khí: ").strip()
    if not name:
        print("Tên vũ khí không được để trống!")
        return

    try:
        base_damage = int(input("Nhập sát thương gốc: "))
        if base_damage <= 0:
            print("\nGiá trị phải lớn hơn 0!")
            return

        upgrade_level = int(input("Nhập cấp cường hóa: "))
        if upgrade_level <= 0:
            print("\nGiá trị phải lớn hơn 0!")
            return

        # Khởi tạo đối tượng vũ khí vật lý mới
        new_weapon = Weapon(name, base_damage, upgrade_level)
        inventory.append(new_weapon)

        print("\n>> Rèn vũ khí vật lý thành công!")
        print(f"Tên vũ khí: {new_weapon.name}")
        print("Loại: Weapon")
        print(f"Cấp cường hóa: {new_weapon.upgrade_level}")
        print(f"Sát thương tổng: {new_weapon.calculate_total_damage():.0f}")

    except ValueError:
        print("\nLỗi: Vui lòng nhập dữ liệu đầu vào là một số nguyên hợp lệ!")


def forge_magic_sword(inventory):
    print("\n--- RÈN KIẾM MA THUẬT ---")
    name = input("Nhập tên kiếm ma thuật: ").strip()
    if not name:
        print("Tên kiếm không được để trống!")
        return

    try:
        base_damage = int(input("Nhập sát thương gốc: "))
        if base_damage <= 0:
            print("\nGiá trị phải lớn hơn 0!")
            return

        upgrade_level = int(input("Nhập cấp cường hóa: "))
        if upgrade_level <= 0:
            print("\nGiá trị phải lớn hơn 0!")
            return

        magic_power = int(input("Nhập sức mạnh phép thuật: "))
        if magic_power <= 0:
            print("\nGiá trị phải lớn hơn 0!")
            return

        # Khởi tạo đối tượng kiếm ma thuật đa kế thừa
        new_magic_sword = MagicSword(name, base_damage, upgrade_level, magic_power)
        inventory.append(new_magic_sword)

        print("\n>> Rèn kiếm ma thuật thành công!")
        print(item_glow := new_magic_sword.cast_glow())
        print(f"Tên vũ khí: {new_magic_sword.name}")
        print("Loại: MagicSword")
        print(f"Cấp cường hóa: {new_magic_sword.upgrade_level}")
        print(f"Sát thương gốc: {new_magic_sword.base_damage}")
        print(f"Sức mạnh phép thuật: {new_magic_sword.magic_power}")
        print(f"Sát thương tổng: {new_magic_sword.calculate_total_damage():.0f}")

    except ValueError:
        print("\nLỗi: Vui lòng nhập dữ liệu đầu vào là số hợp lệ!")


def appraise_weapons(inventory):
    print("\n--- THẨM ĐỊNH VŨ KHÍ ---")
    if len(inventory) < 2:
        print("Cần ít nhất 2 vũ khí trong kho để thẩm định!")
        return

    v1 = inventory[0]
    v2 = inventory[1]

    print("Vũ khí thứ nhất:")
    print(f"{v1.name} | Loại: {v1.__class__.__name__} | Sát thương: {v1.calculate_total_damage():.0f}\n")
    print("Vũ khí thứ hai:")
    print(f"{v2.name} | Loại: {v2.__class__.__name__} | Sát thương: {v2.calculate_total_damage():.0f}\n")

    # Sử dụng toán tử > được nạp chồng thông qua __gt__
    if v1 > v2:
        print(f"Kết quả: {v1.name} mạnh hơn {v2.name}.")
    elif v2 > v1:
        print(f"Kết quả: {v2.name} mạnh hơn {v1.name}.")
    else:
        print("Kết quả: Hai vũ khí có sức mạnh ngang nhau.")


def fuse_weapons(inventory):
    print("\n--- DUNG HỢP VŨ KHÍ ---")
    if len(inventory) < 2:
        print("Cần ít nhất 2 vũ khí trong kho để dung hợp!")
        return

    print("Đang dung hợp 2 vũ khí đầu tiên trong kho...\n")
    v1 = inventory[0]
    v2 = inventory[1]

    print(f"Vũ khí 1: {v1.name} | Cấp: {v1.upgrade_level} | Sát thương: {v1.calculate_total_damage():.0f}")
    print(f"Vũ khí 2: {v2.name} | Cấp: {v2.upgrade_level} | Sát thương gốc: {v2.base_damage}")

    # Sử dụng toán tử + được nạp chồng thông qua __add__
    new_weapon = v1 + v2

    if new_weapon is not None:
        # Xóa 2 vũ khí cũ khỏi kho đồ
        inventory.pop(0)
        inventory.pop(0)
        
        # Thêm vũ khí dung hợp mới vào đầu danh sách
        inventory.insert(0, new_weapon)

        print("\n>> Dung hợp vũ khí thành công!")
        print(f"Đã xóa khỏi kho: {v1.name}")
        print(f"Đã xóa khỏi kho: {v2.name}\n")
        print(f"Vũ khí mới: {new_weapon.name}")
        print("Loại: Weapon")
        print(f"Cấp cường hóa: {new_weapon.upgrade_level}")
        print(f"Sát thương tổng: {new_weapon.calculate_total_damage():.0f}")


# ==========================================
# ĐIỀU HƯỚNG MAIN MENU
# ==========================================

def main():
    inventory = []

    while True:
        print("\n===== LÒ RÈN VŨ KHÍ RIKKEI STUDIOS ===================")
        print("1. Xem kho vũ khí & Sát thương tổng")
        print("2. Rèn Vũ khí Vật lý (Tạo Weapon)")
        print("3. Rèn Kiếm Ma Thuật (Tạo MagicSword)")
        print("4. Thẩm định vũ khí (So sánh lớn hơn)")
        print("5. Dung hợp vũ khí (Cộng dồn cấp độ)")
        print("6. Thoát game")
        print("======================================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()
        
        if choice == '1':
            view_inventory(inventory)
        elif choice == '2':
            forge_weapon(inventory)
        elif choice == '3':
            forge_magic_sword(inventory)
        elif choice == '4':
            appraise_weapons(inventory)
        elif choice == '5':
            fuse_weapons(inventory)
        elif choice == '6':
            print("\nThoát Lò Rèn. Hẹn gặp lại Anh hùng!")
            break
        else:
            print("\nLựa chọn không hợp lệ! Vui lòng chọn lại từ 1 đến 6.")

if __name__ == "__main__":
    main()