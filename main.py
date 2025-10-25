from customtkinter import *
from PIL import Image
from socket import *

# ⬅️ ➡️
class MainWindow(CTk):
    def __init__(self):
        super().__init__()
        self.geometry('500x500')
        self.title('LogiTalk')
        self.name = 'maksym'
        # menu Frame
        self.menu_frame = CTkFrame(self, width=0, height = 300)
        self.menu_frame.pack_propagate(False)
        self.menu_frame.place(x=0, y =0)
        self.is_show_menu = False
        self.speed_animate_menu = 5
        self.btn = CTkButton(self, text ='меню',width= 30, command = self.show_menu)
        self.btn.place(x=0, y=0)

        # main
        self.chat_field = CTkScrollableFrame(self)
        self.chat_field.place(x= 0, y= 0)
        self.message_entry = CTkEntry(self, placeholder_text= 'Повідомлення:', height = 40)
        self.message_entry.place(x= 0, y= 0)
        self.send_button = CTkButton(self, text= '>>', width = 50, height = 40, command = self.send_message) #command= pass
        self.send_button.place(x= 0,y= 0)

        self.connect_to_server()
        self.adaptive_ui()

    def connect_to_server(self):
        try:
            sock = socket(AF_INET, SOCK_STREAM)
            sock.connect(('localhost', 8080))
            sock.send(self.name.encode())
        except:
            self.add_message('Не вдалося зайти на сервер!')

    def send_message(self):
        message = self.message_entry.get()
        if message:
            try:
                self.sock.send(message.encode())
                self.add_message(message)
            except:
                self.add_message('Помилка! Повідомлення не відравилось.')
            self.message_entry.delete(0, END)


    def add_message(self, text):
        #self.chat_field.configure(state = 'normal')
        #self.chat_field.label_text = END, text + '\n'
        #self.chat_field.configure(state='disable')
        pass

    def get_name(self):
        name = self.entry_name.get()
        if name:
            self.name = self.entry_name.get()
            self.destroy_menu_widgets()
            self.create_menu_widgets()

    def create_menu_widgets(self):
        self.img = CTkImage(light_image=Image.open('DinoRun1.png'), size=(100, 100)) #картинка
        self.user_img = CTkLabel(self.menu_frame, text='', image=self.img)
        self.user_img.pack(pady=15)
        self.user_name_label = CTkLabel(self.menu_frame, text= self.name)
        self.user_name_label.pack(pady=10)
        self.entry_name = CTkEntry(self.menu_frame, placeholder_text="Змінити ім'я:")
        self.entry_name.pack()
        self.btn_accept = CTkButton(self.menu_frame, text='змінити', width=self.entry_name.winfo_width() / 2, command = self.get_name)
        self.btn_accept.pack(pady=5)

    def destroy_menu_widgets(self):
        self.user_img.destroy()
        self.user_name_label.destroy()
        self.entry_name.destroy()
        self.btn_accept.destroy()

    def show_menu(self):
        if not self.is_show_menu:
            if self.menu_frame.winfo_width() <= 200:
                self.menu_frame.configure(width= 200) #self.menu_frame.winfo_width() + self.speed_animate_menu
                #self.after(10, self.show_menu)
                self.is_show_menu = True
                self.create_menu_widgets()
        else:
            self.is_show_menu = False
            if self.menu_frame.winfo_width() > 5:
                self.menu_frame.configure(width= -1) #self.menu_frame.winfo_width() - self.speed_animate_menu
                #self.after(10, self.show_menu)
            self.destroy_menu_widgets()

    def adaptive_ui(self):
        self.menu_frame.configure(height=self.winfo_height())
        self.chat_field.place(x = self.winfo_width() - self.menu_frame.winfo_width()) # за бажанням
        self.chat_field.configure(width= self.winfo_width() - self.menu_frame.winfo_width() - 20, height= self.winfo_height() - 40) # за бажанням
        self.send_button.place(x= self.winfo_width() - self.send_button.winfo_width(), y = self.winfo_height() - self.send_button.winfo_height())
        self.message_entry.place(x = self.menu_frame.winfo_width(), y = self.winfo_height() - self.message_entry.winfo_height())
        self.message_entry.configure(width= self.winfo_width() - self.menu_frame.winfo_width() - self.send_button.winfo_width())

        self.after(30, self.adaptive_ui)





MainWindow().mainloop()