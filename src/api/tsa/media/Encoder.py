# -*- coding: utf-8 -*-
# import logging
from abc import ABC, abstractmethod
from os.path import basename, exists, getsize
import subprocess


class AbstractEncoder(ABC):
    """
    Encode media based on catalogue number.
    """
    @abstractmethod
    def encode(result):
        """Abstract class method"""
        raise NotImplementedError

    def _check_inpath(inpath):
        if not inpath:
            raise ValueError("No input file was given.")

        if not exists(inpath):
            raise ValueError("Input file %s not found." % (inpath))

        if not inpath[-4:] == '.wav':
            raise ValueError("Input file %s is not an wav file." % (inpath))


class Mp3Encoder(AbstractEncoder):
    """Converts wav to mp3."""

    def encode(inpath):
        """
        Parameters:
        inpath: string, required, path to a WAV file
        outpath: string, required, path where to store encoded file
        Returns:
            full_mp3_path, mp3_filename, mp3_download_length
        Raises ValueError if:
        - no filepath was given
        - infile not found
        - infile wrong format
        Raises RuntimeError:
            - when call to external converter (lame) fails
        """
        Mp3Encoder._check_inpath(inpath)

        mp3_filename = '%s.mp3' % basename(inpath)[0:-4]
        full_mp3_path = '/tmp/%s' % mp3_filename
        if not exists(full_mp3_path):
            resp = subprocess.call([
                'lame', '-V2', inpath, full_mp3_path
            ])
            if resp != 0:
                raise RuntimeError(
                    """Call to external converter failed with error code %d.
                    See container log for details.""" % (resp))

        mp3_download_length = getsize(full_mp3_path)

        return full_mp3_path, mp3_filename, mp3_download_length


class FlacEncoder(AbstractEncoder):
    """Converts wav to mp3."""

    def encode(inpath):
        """
        Parameters:
        inpath: string, required, path to a WAV file
        outpath: string, required, path where to store encoded file
        Returns:
            full_flac_path, mflac_filename, flac_download_length
        Raises ValueError if:
        - no filepath was given
        - infile not found
        - infile wrong format
        Raises RuntimeError:
            - when call to external converter (lame) fails
        """
        FlacEncoder._check_inpath(inpath)

        flac_filename = '%s.flac' % basename(inpath)[0:-4]
        full_flac_path = '/tmp/%s' % flac_filename
        if not exists(full_flac_path):
            resp = subprocess.call([
                'ffmpeg', '-i', inpath, full_flac_path
            ])
            if resp != 0:
                raise RuntimeError(
                    """Call to external converter failed with error code %d.
                    See container log for details.""" % (resp))

        flac_download_length = getsize(full_flac_path)

        return full_flac_path, flac_filename, flac_download_length


class WavLowEncoder(AbstractEncoder):
    """Converts wav to mp3."""

    def encode(inpath):
        """
        Parameters:
        inpath: string, required, path to a WAV file
        outpath: string, required, path where to store encoded file
        Returns:
            full_flac_path, mflac_filename, flac_download_length
        Raises ValueError if:
        - no filepath was given
        - infile not found
        - infile wrong format
        Raises RuntimeError:
            - when call to external converter (lame) fails
        """
        WavLowEncoder._check_inpath(inpath)

        low_filename = '%s_low.wav' % basename(inpath)[0:-4]
        full_low_path = '/tmp/%s' % low_filename
        if not exists(full_low_path):
            resp = subprocess.call([
                'ffmpeg', '-i', inpath, '-f', 'wav',
                '-acodec', 'pcm_s16le', '-ar', '48000', '-ac', 1,
                full_low_path
            ])
            if resp != 0:
                raise RuntimeError(
                    """Call to external converter failed with error code %d.
                    See container log for details.""" % (resp))

        low_download_length = getsize(full_low_path)

        return full_low_path, low_filename, low_download_length
