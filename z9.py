class Track:
    def __init__(self, title, artist, duration=None):
        self.title=title
        self.artist=artist
        self.duration=duration

    def __str__(self):
        if self.duration is None:
            return f"{self.title} - {self.artist}"
        return f"{self.title} - {self.artist} ({self.duration})"

class Playlist:
    def __init__(self, name):
        self.name=name
        self._tracks=[]

    def add(self, track):
        self._tracks.append(track)

    def __len__(self):
        return len(self._tracks)

    def __getitem__(self, index):
        return self._tracks[index]

    def __add__(self, other):
        if not isinstance(other, Playlist):
            return NotImplemented
        merged=Playlist(f"{self.name} + {other.name}")
        merged._tracks=self._tracks + other._tracks
        return merged

    def __str__(self):
        titles=", ".join(track.title for track in self._tracks)
        return f"Плейлист «{self.name}»: {titles}"

def main():
    first=Playlist("энергик")
    first.add(Track("М3ТР0Н0М", "fever lie, rompy"))
    first.add(Track("МЕНЯЮ ПОГОДУ", "dmtboy"))
    first.add(Track("кит", "diklor"))

    second=Playlist("депреси(")
    second.add(Track("шум", "dailylair"))
    second.add(Track("дай послушать", "di4umi"))

    print(first)
    print("len(first) =", len(first))
    print("first[0] =", first[0])
    print("first[-1] =", first[-1])

    print("Перебор циклом for:")
    for track in first:
        print("  ", track)

    merged=first + second
    print("Объединённый плейлист:", merged)
    print("len(merged) =", len(merged))
    print("len(first) после объединения =", len(first))

if __name__=="__main__":
    main()