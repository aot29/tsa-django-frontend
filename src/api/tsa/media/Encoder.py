# -*- coding: utf-8 -*-
import logging
from abc import ABC, abstractmethod
import os.path
from os.path import basename, exists, getsize
import subprocess


class AbstractEncoder(ABC):
    """
    Encode media based on catalogue number.
    """

    CACHE = "/cache"

    @abstractmethod
    def encode(result):
        """Abstract class method"""
        raise NotImplementedError

    def _check_inpath(inpath):
        logging.info(inpath)
        if not inpath:
            raise ValueError("No input file was given.")

        if not exists(inpath):
            raise ValueError("Input file %s not found." % (inpath))

        if not (inpath[-4:] == '.wav' or inpath[-4:] == '.WAV'):
            raise ValueError("Input file %s is not an wav file." % (inpath))


class Mp3Encoder(AbstractEncoder):
    """Converts wav to mp3."""

    def encode(inpath):
        """
        Looks in /wavdata whether the mp3 already exists.
        If it doesn't, looks in /cache, whether it has already been encoded.
        If it hasn't, encodes and stores in /cache.
        Uses lame encoder.

        Parameters:
        inpath: string, required, path to a WAV file

        Returns:
            full_path, filename, download_length
        Raises ValueError if:
        - no filepath was given
        - infile not found
        - infile wrong format
        Raises RuntimeError:
            - when call to external converter (lame) fails
        """
        # check whether wav (or WAV) file exists, except if it doesn't
        Mp3Encoder._check_inpath(inpath)

        # check whether mp3 file exists in wavdata, return mp3 path etc
        full_mp3_path = '%s.mp3' % inpath[0:-4]
        if exists(full_mp3_path):
            mp3_filename = '%s.mp3' % basename(inpath)[0:-4]
            mp3_download_length = getsize(full_mp3_path)
            return full_mp3_path, mp3_filename, mp3_download_length

        # check whether mp3 exists in cache
        mp3_filename = '%s.mp3' % basename(inpath)[0:-4]
        full_mp3_path = os.path.join(AbstractEncoder.CACHE, mp3_filename)

        # if it doesn't, encode and store in cache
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
        Looks in /cache, whether it has already been encoded.
        If it hasn't, encodes and stores in /cache.
        (Note: there are no flac files in wavdata, as is the case for some mp3s)
        Uses ffmpeg encoder.

        Parameters:
        inpath: string, required, path to a WAV file

        Returns:
            full_path, filename, download_length
        Raises ValueError if:
        - no filepath was given
        - infile not found
        - infile wrong format
        Raises RuntimeError:
            - when call to external converter (lame) fails
        """
        # check whether wav (or WAV) file exists, except if it doesn't
        FlacEncoder._check_inpath(inpath)

        # check whether flac exists in cache
        flac_filename = '%s.flac' % basename(inpath)[0:-4]
        full_flac_path = os.path.join(AbstractEncoder.CACHE, flac_filename)

        # if it doesn't, encode and store in cache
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
        Looks in /cache, whether it has already been encoded.
        If it hasn't, encodes and stores in /cache.
        Uses ffmpeg encoder.

        Parameters:
        inpath: string, required, path to a WAV file

        Returns:
            full_path, filename, download_length
        Raises ValueError if:
        - no filepath was given
        - infile not found
        - infile wrong format
        Raises RuntimeError:
            - when call to external converter (lame) fails
        """
        # check whether wav (or WAV) file exists, except if it doesn't
        WavLowEncoder._check_inpath(inpath)

        # check whether *_low.wav exists in cache
        low_filename = '%s_low.wav' % basename(inpath)[0:-4]
        full_low_path = os.path.join(AbstractEncoder.CACHE, low_filename)

        # if it doesn't, encode and store in cache
        if not exists(full_low_path):
            resp = subprocess.call([
                'ffmpeg', '-i', inpath, '-f', 'wav',
                '-acodec', 'pcm_s16le', '-ar', '48000',
                full_low_path
            ])
            if resp != 0:
                raise RuntimeError(
                    """Call to external converter failed with error code %d.
                    See container log for details.""" % (resp))

        low_download_length = getsize(full_low_path)

        return full_low_path, low_filename, low_download_length
