class Auction:
    def __init__(self, name, price, duration):
        self.name = name
        self.price = price
        self.duration = duration
        self.bidders = []

    def add_bidder(self, bidder):
        self.bidders.append(bidder)

    def start_auction(self):
        print(f"Auction for {self.name} started with price {self.price} and duration {self.duration} seconds")
        for i in range(self.duration):
            print(f"Remaining time: {self.duration - i} seconds")
            for bidder in self.bidders:
                bid = float(input(f"Enter bid for {bidder.name}: "))
                if bid > self.price:
                    self.price = bid
                    print(f"New highest bid: {self.price} by {bidder.name}")
            print()
        print(f"Auction for {self.name} finished with final price {self.price}")

class Bidder:
    def __init__(self, name):
        self.name = name

auction = Auction("Product", 100.0, 10)
bidder1 = Bidder("John")
bidder2 = Bidder("Alice")
auction.add_bidder(bidder1)
auction.add_bidder(bidder2)
auction.start_auction()

class AuctionSimulator:
    def __init__(self):
        self.auctions = []

    def add_auction(self, auction):
        self.auctions.append(auction)

    def start_simulator(self):
        for auction in self.auctions:
            auction.start_auction()
            print()

simulator = AuctionSimulator()
simulator.add_auction(auction)
simulator.start_simulator()

class RealtimeAuctionSimulator:
    def __init__(self):
        self.auctions = []

    def add_auction(self, auction):
        self.auctions.append(auction)

    def start_simulator(self):
        import threading
        for auction in self.auctions:
            threading.Thread(target=auction.start_auction).start()

realtime_simulator = RealtimeAuctionSimulator()
realtime_simulator.add_auction(auction)
realtime_simulator.start_simulator()