def f(*args, **kwargs):
    print('named:', kwargs)

#print(*objects, sep=' ', end='\n', file=sys.stdout, flush=False)
f(galleons=100,sickles=50,knuts=25)    