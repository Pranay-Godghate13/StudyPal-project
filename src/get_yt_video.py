from youtubesearchpython import VideosSearch

def get_yt_video_link(query):
    video_search=VideosSearch(query=query,limit=3)
    result=video_search.result()
    video_title=[video['title'] for video in result['result']]
    video_links=[video['link'] for video in result['result']]
    return video_title,video_links


# user_query="Explain adaptive radiation"
# video_title,video_link=get_yt_video_link(user_query)
# print(video_title,video_link)