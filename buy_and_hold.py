import backtrader as bt

class BuyAndHold(bt.Strategy):
    def __init__(self):
        self.values = []
    def next(self):
        self.values.append((self.data.datetime.date(0).isoformat(), self.broker.getvalue()))
        if not self.position:
            size = int(self.broker.getcash() / self.data.close[0])
            if size > 0:
                self.buy(size=size)
