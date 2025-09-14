`def get_peer_node(username):`
function name is "get_peer_node".
username: name of the returned node.
Returns: a node by name.

`def join_group(node, group):`
function name is "join_group".
node: node to join group.
group: group to join.
Returns: nothing. Function is self-explanatory.

def chat_task(ctx, pipe, n, group):
function name is "chat_task".
ctx: Doesn't seem to do anything. There's a warning that says "Parameter 'ctx' value is not used".
pipe: Seems to be the communication channel.
n: Client node
group: Group that the user is chatting in.
Returns: nothing. Seems to be the "Main" function of the whole chat system.

def get_channel(node, group):
function name is "get_channel".
node: UNSURE
group: UNSURE
Returns: A channel? Context suggests yes, but that's not obvious from the source code. Also, what exactly is a "channel" in this program? I thought "group" was standing in for that purpose, but I guess not?