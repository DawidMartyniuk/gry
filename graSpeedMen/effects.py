class Effects:
    def __init__(self, game):
        self.game = game
    def on_dirt(self, block, player):
        print("efekt dirt", block.rect.topleft)
        # modyfikuj player / world przez self.game
        