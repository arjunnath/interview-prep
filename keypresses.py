# Questions from interview
#
# # Write a function that, given a list of keypresses, returns the string 
# # that those keypresses would create.
# # [ 'a' , 'b' , 'c', 'B'] = 'ab'
# #  a, b , B, c  , c
 
# # Instead of receiving an array of keypresses in memory, imagine these keypresses are coming 
# # from users in a web app and being sent to a backend service in real time.
# Continuing to more systems design topics :
# # How would you design a system that:
# # - ingests keypress events for many user sessions
#   websocket or similar, 
# # - keeps track of the current text for each session
#   simple mq per client
#   every connectoin --> mq (per client)
#   backend consumes off the client mq
# # - lets clients fetch the latest text
#    1 - read from server, read_latest() -> return what server consumed
#    2- cache at the client , show user what they recently typed/sent
#       - server needs to ack what it consumed
# # - survives restarts without losing state
#     - server side restart
#         Redis (key/val server) with persistence enabled
#         client MQ -> persistence enabled
#         sesssion cookies 
#         persistence --> server side disk space
# # - deals with duplicate or out-of-order events
# Assume one user per session, so you do not need to solve collaborative editing.
# Talk me through your API design, data model, storage approach, how you'd keep the current
# text up to date, and how you'd scale it. 
 
# [ 'B']


"""
    We assume here that "B" represents backspace
    example keypresses : [ 'B', 'c', 'x']  , output "cx"
"""
def keypress(input : list) -> str :
  if not list :
    return ""
  ret_list = []
  for i in input :
    if i != 'B' :
      ret_list.append(i)
    elif i == 'B':
      if ret_list : 
        ret_list.pop()
  return "".join(ret_list)


test_list = [
  [ ['a', 'b', 'B', 'c', 'c'] , "acc" ],
  [ ['a', 'b', 'c', 'c', 'B',] , "abc" ],
  [ ['a','B',] , "" ],
  [ [] , "" ],
  [ ['B'] , "" ],
  [ ['B', 'B'], ""] ,
  [ ['B', 'B', 'c', 'x','y'], "cxy"]
  
]

for test in test_list :
  print(f'input {test[0]}, expected: {test[1]}, result: {keypress(test[0])}')
