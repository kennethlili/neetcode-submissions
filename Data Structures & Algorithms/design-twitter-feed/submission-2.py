"""
Twitter() init the obj
    tweets:
    [tweet]
        userId:
            [(timestamp, userId)]

        keep 10
    following
        {followerId : set()}

postTweet(userid, tweetid)
    tweetid is unique

    assign the tweetid to userid
getNewsFeed(userId)
    at most 10 most recent tweetId
    include
        user itself post
        following user post
    order from most recent to least

    get the user following tweet and the tweet of itself
    maintain the time or the order the

    who post it(userId)
    when (timestamp)
    what tweetId


follow(followerid, followeeId)

unfollow(followerid, followeeId)


1 : []
2: []
3: []

"""


class Twitter:
    def __init__(self):
        self.tweets = {}
        self.follow_map = {}
        self.ts = -1

    def postTweet(self, userId: int, tweetId: int) -> None:
        if userId not in self.tweets:
            self.tweets[userId] = []
        self.tweets[userId].append((self.ts, tweetId))
        if len(self.tweets[userId])  > 10:
            self.tweets[userId].pop(0)
        self.ts -= 1

    def getNewsFeed(self, userId: int) -> List[int]:
        following = set()
        if userId in self.follow_map:
            following = self.follow_map[userId]
        max_heap = []
        for follow in following:
            if follow in self.tweets:
                for tweet in self.tweets[follow]:
                    heapq.heappush(max_heap, tweet)
        if userId in self.tweets:
            for tweet in self.tweets[userId]:
                    heapq.heappush(max_heap, tweet)
        res = []
        for _ in range(10):
            if not max_heap:
                break
            (_, tweetId)=heapq.heappop(max_heap)
            res.append(tweetId)
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.follow_map:
            self.follow_map[followerId] = set()
        self.follow_map[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.follow_map and followeeId in self.follow_map[followerId]:
            self.follow_map[followerId].remove(followeeId)
