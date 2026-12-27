---
layout: reader
lang: id
title: Merancang online chat
---


[Unduh notebook Indonesia](online_chat-id.ipynb)


Notebook ini disusun oleh [Donne Martin](https://github.com/donnemartin). Informasi sumber dan lisensi tersedia di [GitHub](https://github.com/donnemartin/system-design-primer).

<a id="design-an-online-chat"></a>

# Merancang online chat

<a id="constraints-and-assumptions"></a>

## Constraint dan asumsi

* Anggap kita berfokus pada workflow berikut:
    * Hanya percakapan teks
    * Pengguna
        * Menambahkan pengguna
        * Menghapus pengguna
        * Memperbarui pengguna
        * Menambahkan ke daftar teman seorang pengguna
            * Menambahkan permintaan pertemanan
                * Menyetujui permintaan pertemanan
                * Menolak permintaan pertemanan
        * Menghapus dari daftar teman seorang pengguna
    * Membuat group chat
        * Mengundang teman ke group chat
        * Mengirim pesan ke group chat
    * Private chat 1-1
        * Mengundang teman ke private chat
        * Mengirim pesan ke private chat
* Pada tahap awal, tidak perlu memperhatikan scaling

<a id="solution"></a>

## Solusi

```python
%%writefile online_chat.py
from abc import ABCMeta


class UserService(object):

    def __init__(self):
        self.users_by_id = {}  # key: user id, value: User

    def add_user(self, user_id, name, pass_hash):  # ...
    def remove_user(self, user_id):  # ...
    def add_friend_request(self, from_user_id, to_user_id):  # ...
    def approve_friend_request(self, from_user_id, to_user_id):  # ...
    def reject_friend_request(self, from_user_id, to_user_id):  # ...


class User(object):

    def __init__(self, user_id, name, pass_hash):
        self.user_id = user_id
        self.name = name
        self.pass_hash = pass_hash
        self.friends_by_id = {}  # key: friend id, value: User
        self.friend_ids_to_private_chats = {}  # key: friend id, value: private chats
        self.group_chats_by_id = {}  # key: chat id, value: GroupChat
        self.received_friend_requests_by_friend_id = {}  # key: friend id, value: AddRequest
        self.sent_friend_requests_by_friend_id = {}  # key: friend id, value: AddRequest

    def message_user(self, friend_id, message):  # ...
    def message_group(self, group_id, message):  # ...
    def send_friend_request(self, friend_id):  # ...
    def receive_friend_request(self, friend_id):  # ...
    def approve_friend_request(self, friend_id):  # ...
    def reject_friend_request(self, friend_id):  # ...


class Chat(metaclass=ABCMeta):

    def __init__(self, chat_id):
        self.chat_id = chat_id
        self.users = []
        self.messages = []


class PrivateChat(Chat):

    def __init__(self, first_user, second_user):
        super(PrivateChat, self).__init__()
        self.users.append(first_user)
        self.users.append(second_user)


class GroupChat(Chat):

    def add_user(self, user):  # ...
    def remove_user(self, user):  # ... 


class Message(object):

    def __init__(self, message_id, message, timestamp):
        self.message_id = message_id
        self.message = message
        self.timestamp = timestamp


class AddRequest(object):

    def __init__(self, from_user_id, to_user_id, request_status, timestamp):
        self.from_user_id = from_user_id
        self.to_user_id = to_user_id
        self.request_status = request_status
        self.timestamp = timestamp


class RequestStatus(Enum):

    UNREAD = 0
    READ = 1
    ACCEPTED = 2
    REJECTED = 3
```

```text
Overwriting online_chat.py
```
