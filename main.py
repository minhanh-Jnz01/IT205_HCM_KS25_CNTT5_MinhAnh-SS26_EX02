'''

1. Vòng lặp for hero in team_heroes: hero.use_ultimate() thể hiện tính chất Đa hình (Polymorphism) trong Python như thế nào?
   ->
   Đa hình (Polymorphism) cho phép nhiều đối tượng khác nhau cùng sử dụng chung một tên phương thức nhưng thực hiện các hành vi khác nhau. Trong vòng lặp, mỗi phần tử đều được gọi bằng hero.use_ultimate(), tuy nhiên Mage sẽ thực hiện chiêu cuối của Mage còn Assassin sẽ thực hiện chiêu cuối của Assassin nếu được cài đặt đúng. Python sẽ tự động xác định phương thức phù hợp dựa trên kiểu thực tế của đối tượng tại thời điểm chạy.

2. Với đoạn code cũ (không dùng thư viện abc), đối tượng Assassin vẫn được tạo ra thành công và đưa vào mảng trận đấu. Game chỉ văng lỗi NotImplementedError vào đúng khoảnh khắc nào? Tại sao việc báo lỗi muộn như vậy lại là thảm họa đối với trải nghiệm người chơi?
   ->
   Game chỉ phát sinh lỗi NotImplementedError khi vòng lặp giao tranh chạy đến lệnh hero.use_ultimate() của đối tượng Assassin. Điều này xảy ra sau khi trận đấu đã được tải thành công. Việc báo lỗi muộn như vậy rất nguy hiểm vì người chơi đã vào được trận đấu nhưng game lại bị crash giữa chừng, gây mất trải nghiệm và khó phát hiện lỗi trong quá trình kiểm thử.

3. Khi bạn import và sử dụng module abc (Abstract Base Classes) kèm decorator @abstractmethod cho lớp Hero, nếu lớp Assassin vẫn ngoan cố không ghi đè hàm use_ultimate(), thì lỗi sẽ văng ra vào thời điểm nào? (Lúc loading ván đấu hay lúc giao tranh?).
   ->
   Lỗi sẽ xuất hiện ngay lúc khởi tạo đối tượng Assassin, tức là trong giai đoạn loading ván đấu. Python sẽ không cho phép tạo đối tượng từ một lớp chưa cài đặt đầy đủ các phương thức trừu tượng được khai báo bằng @abstractmethod.

4. Nguyên lý Fail Fast (Thất bại nhanh/Báo lỗi sớm) được thể hiện như thế nào khi chúng ta áp dụng Abstract Base Classes vào kiến trúc Game?
   ->
   Nguyên lý Fail Fast được thể hiện bằng cách phát hiện và báo lỗi ngay khi lập trình viên tạo đối tượng từ một lớp chưa hoàn thiện. Thay vì đợi đến lúc giao tranh mới phát hiện lỗi, hệ thống sẽ chặn lỗi ngay từ giai đoạn khởi tạo đối tượng. Điều này giúp phát hiện bug sớm, dễ sửa lỗi hơn và tránh làm gián đoạn trải nghiệm của người chơi.
   '''
from abc import ABC, abstractmethod


class Hero(ABC):
    @abstractmethod
    def use_ultimate(self):
        pass


class Mage(Hero):
    def use_ultimate(self):
        print("🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!")


class Assassin(Hero):
    def use_ultimate(self):
        print("🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")


print("--- LOADING TRẬN ĐẤU ---")

team_heroes = [Mage(), Assassin()]

print("Tải trận đấu thành công! Các tướng đã sẵn sàng...")

print("\n--- GIAO TRANH TỔNG BẮT ĐẦU ---")

for hero in team_heroes:
    hero.use_ultimate()