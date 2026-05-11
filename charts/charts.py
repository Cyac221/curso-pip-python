import matplotlib.pyplot as plt

def make_piechart():
    labels = ['A','B','C']
    values = [200,34,120]

    fig,ax = plt.subplots()
    ax.pie(values,labels=labels)
    plt.savefig('Pie.png')
    plt.close()

