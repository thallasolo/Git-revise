class EmailSender:
    def send(self,to,msg):
        self.__connect()
        self.__format(msg)
        self.__transfer(to)
        print("Email   Sent..")

    def __connect(self):
        print("Connecting to the server..")

    def __format( self, msg):
        print("Forwarding msg")

    def __transfer(self, to):
        print(f"Sending to {to}")

email = EmailSender()
email.send("shakesphere34@gmail.com","Hello worlds greatest philosopher...!!")
