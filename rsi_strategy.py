import backtrader as bt

class RSI_Strategy(bt.Strategy):
    params = (('rsi_period', 14),)
    def __init__(self):
        self.rsi = bt.indicators.RSI(self.data.close, period=self.p.rsi_period)
        self.values = []
    def next(self):
        self.values.append((self.data.datetime.date(0).isoformat(), self.broker.getvalue()))
        if not self.position and self.rsi[0] < 30:
            self.buy()
        elif self.position and self.rsi[0] > 70:
            self.sell()
