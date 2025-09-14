import lab_chat as lc

def get_username():
    username = input("Enter username:")
    str.strip(username)
    str.upper(username)
    return username

def get_group():
    group = input("Enter name of group chat:")
    str.strip(group)
    str.upper(group)
    return group

def get_message():
    message = input("Enter message:")
    str.strip(message)
    return message

def initialize_chat():
    username = get_username()
    group = get_group()
    node = lc.get_peer_node(username)
    lc.join_group(node, group)
    channel = lc.get_channel(node, group)
    return channel

def start_chat():
    channel = initialize_chat()
    while True:
        try:
            msg = get_message()
            channel.send(msg.encode('utf_8'))
        except (KeyboardInterrupt, SystemExit):
            break
    channel.send("$$STOP".encode('utf_8'))
    print("FINISHED")

# I didn't test this on account of: I didn't have another peer immediately available to test with.
start_chat()