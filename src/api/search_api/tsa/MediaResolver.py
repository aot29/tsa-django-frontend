# -*- coding: utf-8 -*-
from os.path import exists

class MediaResolver:
    """
    Find media based on catalogue number.
    
    Return the URL to the short MP3 preview, 
    as used by the online mp3 player
    """
    def resolve_portal(self, result):
        """
        Use the portal API to get the URL of the short MP3 in the media portal.
        
        result: Django model object, as in tsa_data.main
        return: String URL to MP3 file on media portal
        """
        pass
    
    def resolve_local(self, result):
        """
        Get the URL of the short MP3 in the recordings folder.
        
        result: Django model object, as in tsa_data.main
        return: String URL to local MP3 file
        """
        if not result.filename: return None

        # check if local file exists
        # short MP3 folder is mounted in docker-compose.yml
        short_file = '/var/apache/tierstimmenarchiv.de/html/recordings/%s_short.mp3' % result.filename
        if not exists(short_file): return None

        # return the (relative) url of the file
        short_url_tpl = '/recordings/%s_short.mp3'
        short_url = short_url_tpl % result.filename
        return short_url
        