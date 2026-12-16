
from client_bridge import ClientBridge  # ייבוא המחלקה מהקובץ השני


class ClientApp:  # מחלקה ראשית לניהול אפליקציית הלקוח
    def __init__(self):
        # יצירת מופע (אובייקט) של גשר התקשורת כחלק מתכונות האפליקציה
        self.bridge = ClientBridge(host='127.0.0.1', port=12345)

    def run(self):  # מתודה להרצת הלוגיקה של הלקוח
        print("Client application started.")
        # דוגמה לשימוש באובייקט התקשורת (אפשר להחליף בלוגיקה האמיתית שלך)
        # response = self.bridge.send_data('test_action', {'user': 'student'})
        # print(response)


if __name__ == '__main__':  # בדיקה האם זהו הקובץ הראשי שהורץ
    app = ClientApp()  # יצירת אובייקט מהמחלקה הראשית
    app.run()          # הפעלת האפליקציה
