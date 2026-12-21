from anime.main_download import MainDownload, NewsTemplate, NewsTemplate2
from datetime import datetime, timedelta
import os


# Fall 2026 Anime
class Fall2026AnimeDownload(MainDownload):
    season = "2026-4"
    season_name = "Fall 2026"
    folder_name = '2026-4'

    def __init__(self):
        super().__init__()


# Hyouken no Majutsushi ga Sekai wo Suberu II
class Hyouken2Download(Fall2026AnimeDownload, NewsTemplate):
    title = 'Hyouken no Majutsushi ga Sekai wo Suberu II'
    keywords = [title, 'The Iceblade Sorcerer Shall Rule the World II', 'hyouken']
    website = 'https://hyouken-anime.com/'
    twitter = 'hyouken_pr'
    hashtags = ['冰剣の魔術師', 'hyouken']
    folder_name = 'hyouken2'

    PAGE_PREFIX = website

    def __init__(self):
        super().__init__()

    def run(self):
        self.download_episode_preview()
        self.download_news()

    def download_episode_preview(self):
        try:
            soup = self.get_soup(self.PAGE_PREFIX)
            stories = soup.select('.story-box')
            for story in stories:
                try:
                    episode = ''
                    ep_num = story.select('.story-title p.num')[0].text
                    for a in reversed(ep_num):
                        if a.isnumeric():
                            episode = a + episode
                    if len(episode) == 0:
                        continue
                    episode = str(int(episode)).zfill(2)
                except:
                    continue
                if self.is_image_exists(episode + '_1'):
                    continue
                images = story.select('.ss-container img[src]')
                self.image_list = []
                for i in range(len(images)):
                    image_url = images[i]['src']
                    image_name = episode + '_' + str(i + 1)
                    self.add_to_image_list(image_name, image_url, to_jpg=True)
                self.download_image_list(self.base_folder)
        except Exception as e:
            self.print_exception(e)

    def download_news(self):
        self.download_template_news(page_prefix=self.PAGE_PREFIX, article_select='.news-item', date_select='.date',
                                    title_select='.title', id_select='a')


# Kashita Maryoku wa "Revo Barai" de Kyousei Choushuu
class MaryokuRevoDownload(Fall2026AnimeDownload, NewsTemplate):
    title = 'Kashita Maryoku wa "Revo Barai" de Kyousei Choushuu'
    keywords = [title, 'Magic Repo Man']
    website = 'https://revo-anime.com/'
    twitter = 'revo_anime'
    hashtags = ['魔力リボ']
    folder_name = 'maryokurevo'

    PAGE_PREFIX = website

    def __init__(self):
        super().__init__()

    def run(self):
        self.download_episode_preview()
        self.download_news()

    def download_episode_preview(self):
        try:
            soup = self.get_soup(self.PAGE_PREFIX + 'story/')
            stories = soup.select('.story-list a[href]')
            for story in stories:
                try:
                    episode = ''
                    ep_num = story.select('.story-ep')[0].text
                    for a in ep_num:
                        if a.isnumeric():
                            episode += a
                    if len(episode) == 0:
                        continue
                    episode = str(int(episode)).zfill(2)
                except:
                    continue
                ep_soup = self.get_soup(story['href'])
                if ep_soup is None:
                    continue
                self.image_list = []
                images = ep_soup.select('#story-main .splide__slide img[src]')
                for i in range(len(images)):
                    image_url = images[i]['src']
                    image_name = episode + '_' + str(i + 1)
                    self.add_to_image_list(image_name, image_url, to_jpg=True)
                self.download_image_list(self.base_folder)
        except Exception as e:
            self.print_exception(e)

    def download_news(self):
        self.download_template_news(page_prefix=self.PAGE_PREFIX, article_select='a', date_select='.news-date',
                                    title_select='h2', id_select=None, paging_type=0, next_page_select='.page-numbers',
                                    next_page_eval_index=-1, next_page_eval_index_class='current')


# Kikansha no Mahou wa Tokubetsu desu 2nd Season
class Kikansha2Download(Fall2026AnimeDownload, NewsTemplate):
    title = 'Kikansha no Mahou wa Tokubetsu desu 2nd Season'
    keywords = [title, "A Returner's Magic Should Be Special Season 2", '2nd']
    website = 'https://returners-magic.com/'
    twitter = 'returners_magic'
    hashtags = ['帰還者', 'returnersmagic']
    folder_name = 'kikansha2'

    PAGE_PREFIX = website

    def __init__(self):
        super().__init__()

    def run(self):
        self.download_episode_preview()

    def download_episode_preview(self):
        try:
            story_prefix = self.PAGE_PREFIX + 'story/'
            soup = self.get_soup(story_prefix)
            stories = soup.select('.page_tab__item')
            for story in stories:
                try:
                    episode = str(int(story.select('a[href]')[0].text)).zfill(2)
                except:
                    continue
                if self.is_image_exists(episode + '_1'):
                    continue
                if 'is_current' in story['class']:
                    ep_soup = soup
                else:
                    a_tag = story.select('a[href]')
                    if len(a_tag) == 0:
                        continue
                    story_url = a_tag[0]['href']
                    if story_url.startswith('./'):
                        story_url = story_prefix + story_url[2:]
                    ep_soup = self.get_soup(story_url)
                if ep_soup is None:
                    continue
                self.image_list = []
                images = ep_soup.select('.story_image__main img[src]')
                for i in range(len(images)):
                    image_name = episode + '_' + str(i + 1)
                    image_url = story_prefix + images[i]['src']
                    self.add_to_image_list(image_name, image_url)
                self.download_image_list(self.base_folder)
        except Exception as e:
            self.print_exception(e)


# Kusuriya no Hitorigoto 3rd Season
class Kusuriya3Download(Fall2026AnimeDownload, NewsTemplate):
    title = 'Kusuriya no Hitorigoto 3rd Season'
    keywords = [title, 'The Apothecary Diaries']
    website = 'https://kusuriyanohitorigoto.jp/season3/'
    twitter = 'kusuriya_PR'
    hashtags = ['薬屋のひとりごと']
    folder_name = 'kusuriya3'

    PAGE_PREFIX = website
    FIRST_EPISODE = 49
    FINAL_EPISODE = 72
    IMAGES_PER_EPISODE = 6

    def __init__(self):
        super().__init__()

    def run(self):
        self.download_episode_preview()

    def download_episode_preview(self):
        try:
            template = self.PAGE_PREFIX + 'episodes/img/%s/%s.jpg'
            stop = False
            for i in range(self.FIRST_EPISODE, self.FINAL_EPISODE + 1, 1):
                episode = str(i).zfill(2)
                if self.is_image_exists(episode + '_' + str(self.IMAGES_PER_EPISODE)):
                    continue
                for j in range(self.IMAGES_PER_EPISODE):
                    image_url = template % (str(i), str(j + 1))
                    image_name = episode + '_' + str(j + 1)
                    if self.download_image(image_url, self.base_folder + '/' + image_name) == -1:
                        stop = True
                        break
                if stop:
                    break
        except Exception as e:
            self.print_exception(e)


# Kyouran Reijou Nia Liston
class KyoranReijoDownload(Fall2026AnimeDownload, NewsTemplate):
    title = 'Kyouran Reijou Nia Liston'
    keywords = [title, 'Nia Liston: The Merciless Maiden', 'kyoranreijo']
    website = 'https://kyoranreijo-pr.com/'
    twitter = 'kyoranreijo_pr'
    hashtags = ['凶乱令嬢']
    folder_name = 'kyoranreijo'

    PAGE_PREFIX = website
    IMAGES_PER_EPISODE = 6
    FINAL_EPISODE = 25

    def __init__(self):
        super().__init__()

    def run(self):
        self.download_episode_preview()
        self.download_news()

    def download_episode_preview(self):
        try:
            soup = self.get_soup(self.PAGE_PREFIX + 'story')
            stories = soup.select('.story-box')
            for story in stories:
                try:
                    ep_num = int(story.select('.story-title .small')[0].text)
                except:
                    continue
                episode = str(ep_num).zfill(2)
                if self.is_image_exists(episode + '_1'):
                    continue
                self.image_list = []
                images = story.select('.ss-container img[src]')
                for i in range(len(images)):
                    image_name = episode + '_' + str(i + 1)
                    image_url = images[i]['src']
                    self.add_to_image_list(image_name, image_url, to_jpg=True)
                self.download_image_list(self.base_folder)
        except Exception as e:
            self.print_exception(e)

    def download_news(self):
        self.download_template_news(page_prefix=self.PAGE_PREFIX, article_select='.news-item', date_select='.date',
                                    title_select='.title', id_select='a')

    def download_episode_preview_guess(self, print_invalid=False, download_valid=True):
        if self.is_image_exists(str(self.FINAL_EPISODE).zfill(2) + '_' + str(self.IMAGES_PER_EPISODE)):
            return

        folder = self.create_custom_directory('guess')
        template = self.PAGE_PREFIX + 'wp/wp-content/uploads/%s/%s/%s.jpg'
        current_date = datetime.now() + timedelta(hours=1)
        year = current_date.strftime('%Y')
        month = current_date.strftime('%m')
        is_successful = False
        valid_urls = []
        for j in range(self.IMAGES_PER_EPISODE):
            k = 0
            while k < 20:
                if k == 0:
                    append = ''
                else:
                    append = '-' + str(k)
                image_folder = folder + '/' + year + '/' + month
                image_name = str(j + 1).zfill(2) + append
                if not self.is_image_exists(image_name, image_folder):
                    image_url = template % (year, month, image_name)
                    if self.is_valid_url(image_url, is_image=True):
                        print('VALID - ' + image_url)
                        is_successful = True
                        valid_urls.append({'name': image_name, 'url': image_url, 'folder': image_folder})
                    else:
                        if print_invalid:
                            print('INVALID - ' + image_url)
                        break
                k += 1
        if download_valid and len(valid_urls) > 0:
            for valid_url in valid_urls:
                image_name = valid_url['name']
                image_folder = valid_url['folder']
                if not os.path.exists(image_folder):
                    os.makedirs(image_folder)
                self.download_image(valid_url['url'], image_folder + '/' + image_name, to_jpg=True)
        if is_successful:
            print(self.__class__.__name__ + ' - Guessed correctly!')
        return is_successful


# Magical Explorer
class MajiekuDownload(Fall2026AnimeDownload, NewsTemplate):
    title = 'Magical Explorer'
    keywords = [title, 'majieku']
    website = 'https://majieku.com/'
    twitter = 'Majieku_anime'
    hashtags = ['マジエク']
    folder_name = 'majieku'

    PAGE_PREFIX = website

    def __init__(self):
        super().__init__()

    def run(self):
        self.download_episode_preview()
        self.download_news()

    def download_episode_preview(self):
        episode_url = self.PAGE_PREFIX + 'episodes/'
        try:
            soup = self.get_soup(episode_url, decode=True)
            stories = soup.select('.story__navList a[href]')
            for story in stories:
                try:
                    episode = ''
                    ep_num = story.text
                    for a in ep_num:
                        if a.isnumeric():
                            episode += a
                    if len(episode) == 0:
                        continue
                    episode = str(int(episode)).zfill(2)
                except:
                    continue
                if self.is_image_exists(episode + '_1'):
                    continue
                if '--is-current' in story['class']:
                    ep_soup = soup
                else:
                    ep_soup = self.get_soup(episode_url + story['href'])
                if ep_soup is None:
                    continue
                self.image_list = []
                images = ep_soup.select('.story__imageList img[src]')
                for i in range(len(images)):
                    image_url = episode_url + images[i]['src']
                    image_name = episode + '_' + str(i + 1)
                    self.add_to_image_list(image_name, image_url, to_jpg=True)
                self.download_image_list(self.base_folder)
        except Exception as e:
            self.print_exception(e)

    def download_news(self):
        news_url = self.PAGE_PREFIX + 'news/'
        self.download_template_news(page_prefix=self.PAGE_PREFIX, article_select='.newsList',
                                    date_select='.newsList__date', title_select='.newsList__title', id_select='a',
                                    date_func=lambda x: x[0:4] + '.' + x[5:], a_tag_prefix=news_url, paging_type=1,
                                    next_page_select='.-next')


# Mezametara Saikyou Soubi to Uchuusenmochi Datta node, Ikkodate Mezashite Youhei toshite Jiyuu ni Ikitai
class SaikyoSoubiDownload(Fall2026AnimeDownload, NewsTemplate):
    title = 'Mezametara Saikyou Soubi to Uchuusenmochi Datta node, Ikkodate Mezashite Youhei toshite Jiyuu ni Ikitai'
    keywords = [title, 'Reborn as a Space Mercenary: I Woke Up Piloting the Strongest Starship!', 'mezameza']
    website = 'https://saikyosoubi.com/'
    twitter = 'saikyosoubi'
    hashtags = ['めざめざ']
    folder_name = 'saikyosoubi'

    PAGE_PREFIX = website

    def __init__(self):
        super().__init__()

    def run(self):
        self.download_episode_preview()
        self.download_news()

    def download_episode_preview(self):
        episode_url = self.PAGE_PREFIX + 'story/'
        try:
            soup = self.get_soup(episode_url, decode=True)
            stories = soup.select('.p-story__contents-nav-list-item')
            for story in stories:
                a_tag = story.select('a')
                try:
                    episode = ''
                    ep_num = a_tag[0].text
                    for a in ep_num:
                        if a.isnumeric():
                            episode += a
                    if len(episode) == 0:
                        continue
                    episode = str(int(episode)).zfill(2)
                except:
                    continue
                if self.is_image_exists(episode + '_1'):
                    continue
                if 'is-current' in story['class']:
                    ep_soup = soup
                else:
                    if len(a_tag) == 0:
                        continue
                    ep_soup = self.get_soup(episode_url + a_tag[0]['href'].replace('./', ''))
                if ep_soup is None:
                    continue
                self.image_list = []
                images = ep_soup.select('.p-story__contents-main-image-list-item img[src]')
                for i in range(len(images)):
                    image_url = episode_url + images[i]['src']
                    image_name = episode + '_' + str(i + 1)
                    self.add_to_image_list(image_name, image_url, to_jpg=True)
                self.download_image_list(self.base_folder)
        except Exception as e:
            self.print_exception(e)

    def download_news(self):
        news_url = self.PAGE_PREFIX + 'news/'
        self.download_template_news(page_prefix=self.PAGE_PREFIX, article_select='.l-news__item',
                                    date_select='.l-news__item-date', title_select='.l-news__item-title',
                                    id_select='.l-news__item-link', a_tag_prefix=news_url, paging_type=1,
                                    next_page_select='.c-pagination__item', next_page_eval_index=-1,
                                    next_page_eval_index_class='is-current')


# Sasaki to Pii-chan Season 2
class Sasapi2Download(Fall2026AnimeDownload, NewsTemplate):
    title = 'Sasaki to Pii-chan Season 2'
    keywords = [title, 'Sasaki and Peeps', 'Sasapi', '2nd']
    website = 'https://sasapi-anime.com/'
    twitter = 'sasaki_pichan'
    hashtags = ['ささピー']
    folder_name = 'sasapi2'

    PAGE_PREFIX = website
    FINAL_EPISODE = 12
    IMAGES_PER_EPISODE = 6

    def __init__(self):
        super().__init__()

    def run(self):
        self.download_episode_preview()

    def download_episode_preview(self):
        try:
            template = self.PAGE_PREFIX + 'images/story2/%s/p_%s.jpg'
            stop = False
            for i in range(self.FINAL_EPISODE):
                episode = str(i + 1).zfill(2)
                if self.is_image_exists(episode + '_' + str(self.IMAGES_PER_EPISODE)):
                    continue
                for j in range(self.IMAGES_PER_EPISODE):
                    image_url = template % (str(i + 1).zfill(3), str(j + 1).zfill(3))
                    image_name = episode + '_' + str(j + 1)
                    if self.download_image(image_url, self.base_folder + '/' + image_name) == -1:
                        stop = True
                        break
                if stop:
                    break
        except Exception as e:
            self.print_exception(e)


# Seitokai ni mo Ana wa Aru!
class NamaAnaruDownload(Fall2026AnimeDownload, NewsTemplate):
    title = 'Seitokai ni mo Ana wa Aru!'
    keywords = [title, 'Even the Student Council Has Its Holes!', 'nama anaru']
    website = 'https://nama-anaru.com/'
    twitter = 'nama_anaru'
    hashtags = ['アニメ生穴る']
    folder_name = 'namaanaru'

    PAGE_PREFIX = website

    def __init__(self):
        super().__init__()

    def run(self):
        self.download_episode_preview()
        self.download_news()

    def download_episode_preview(self):
        episode_url = self.PAGE_PREFIX + 'episode/'
        try:
            soup = self.get_soup(episode_url, decode=True)
            stories = soup.select('.p-episode__tab-list-item')
            for story in stories:
                a_tag = story.select('a[href]')
                try:
                    episode = ''
                    ep_num = a_tag[0].text
                    for a in ep_num:
                        if a.isnumeric():
                            episode += a
                    if len(episode) == 0:
                        continue
                    episode = str(int(episode)).zfill(2)
                except:
                    continue
                if self.is_image_exists(episode + '_1'):
                    continue
                if 'is-current' in story['class']:
                    ep_soup = soup
                else:
                    if len(a_tag) == 0:
                        continue
                    ep_soup = self.get_soup(episode_url + a_tag[0]['href'].replace('./', ''))
                if ep_soup is None:
                    continue
                self.image_list = []
                images = ep_soup.select('.swiper-wrapper img[src]')
                for i in range(len(images)):
                    image_url = episode_url + images[i]['src']
                    image_name = episode + '_' + str(i + 1)
                    self.add_to_image_list(image_name, image_url, to_jpg=True)
                self.download_image_list(self.base_folder)
        except Exception as e:
            self.print_exception(e)

    def download_news(self):
        news_url = self.PAGE_PREFIX + 'news/'
        self.download_template_news(page_prefix=self.PAGE_PREFIX, article_select='.p-news__list-item',
                                    date_select='.p-news__list-date', title_select='.p-news__list-ttl',
                                    id_select='a', a_tag_start_text_to_remove='./', a_tag_prefix=news_url,
                                    next_page_select='.-next', paging_type=1)


# Sekai Saikyou no Majo, Hajimemashita
class SekamajoDownload(Fall2026AnimeDownload, NewsTemplate):
    title = 'Sekai Saikyou no Majo, Hajimemashita'
    keywords = [title, "The World's Strongest Witch"]
    website = 'https://sekamajo-anime.com/'
    twitter = 'sekamajo_anime'
    hashtags = ['せかまじょ', '世界最強魔女']
    folder_name = 'sekamajo'

    PAGE_PREFIX = website

    def __init__(self):
        super().__init__()

    def run(self):
        self.download_episode_preview()
        self.download_news()

    def download_episode_preview(self):
        try:
            soup = self.get_soup(self.PAGE_PREFIX + 'story/01')
            stories = soup.select('.story-nav__item')
            for story in stories:
                story_url = self.PAGE_PREFIX + story['href'][1:]
                try:
                    episode = ''
                    ep_num = story.text
                    for a in ep_num:
                        if a.isnumeric():
                            episode += a
                    if len(episode) == 0:
                        continue
                    episode = str(int(episode)).zfill(2)
                except:
                    continue
                if self.is_image_exists(episode + '_1'):
                    continue
                if episode == '01':
                    ep_soup = soup
                else:
                    ep_soup = self.get_soup(story_url)
                if ep_soup is not None:
                    images = ep_soup.select('.story-window__image img[src]')
                    self.image_list = []
                    for i in range(len(images)):
                        image_url = self.PAGE_PREFIX + images[i]['src'][1:]
                        image_name = episode + '_' + str(i + 1)
                        self.add_to_image_list(image_name, image_url, to_jpg=True)
                    self.download_image_list(self.base_folder)
        except Exception as e:
            self.print_exception(e)

    def download_news(self):
        self.download_template_news(page_prefix=self.PAGE_PREFIX, article_select='.article',
                                    date_select='.article__date', title_select='.article__ttl', id_select='a')


# Shinja Zero no Megami-sama to Hajimeru Isekai Kouryaku
class ShinjaZeroDownload(Fall2026AnimeDownload, NewsTemplate):
    title = 'Shinja Zero no Megami-sama to Hajimeru Isekai Kouryaku'
    keywords = [title, 'Full Clearing Another World under a Goddess with Zero Believers']
    website = 'https://zero-believers-anime.com/'
    twitter = 'zero_believers'
    hashtags = ['信者ゼロ']
    folder_name = 'shinjazero'

    PAGE_PREFIX = website
    FINAL_EPISODE = 12
    IMAGES_PER_EPISODE = 6

    def __init__(self):
        super().__init__()

    def run(self):
        self.download_episode_preview()
        self.download_news()

    def download_episode_preview(self):
        template = self.PAGE_PREFIX + 'assets/images/top/story/ep%s/img%s.jpg'
        try:
            stop = False
            for i in range(self.FINAL_EPISODE):
                episode = str(i + 1).zfill(2)
                if self.is_image_exists(episode + '_1'):
                    continue
                for j in range(self.IMAGES_PER_EPISODE):
                    image_url = template % (episode, str(j + 1).zfill(2))
                    image_name = episode + '_' + str(j + 1)
                    result = self.download_image(image_url, self.base_folder + '/' + image_name, to_jpg=True)
                    if result == -1:
                        stop = True
                        break
                if stop:
                    break
        except Exception as e:
            self.print_exception(e)

    def download_news(self):
        self.download_template_news(page_prefix=self.PAGE_PREFIX, article_select='.p-news__item',
                                    date_select='time', title_select='.c-card-news__title', id_select='a',
                                    next_page_select='.next.page-numbers', paging_type=3, paging_suffix='?page=%s')


# Shiotaiou no Satou-san ga Ore ni dake Amai
class ShioamaDownload(Fall2026AnimeDownload):
    title = 'Shiotaiou no Satou-san ga Ore ni dake Amai'
    keywords = [title, 'The Salty Koharu Has a Soft Spot for Me', 'shioama']
    website = 'https://shioama-anime.com/'
    twitter = 'shioamaofficial'
    hashtags = ['しおあま']
    folder_name = 'shioama'

    PAGE_PREFIX = website

    def __init__(self):
        super().__init__()

    def run(self):
        self.download_episode_preview()
        self.download_news()

    def download_episode_preview(self):
        try:
            stories = self.get_json(self.PAGE_PREFIX + 'story.json')
            prefix = self.PAGE_PREFIX + 'story/'
            for story in stories:
                try:
                    episode = str(int(story['no'].replace('#', ''))).zfill(2)
                except Exception:
                    continue
                if self.is_image_exists(episode + '_1'):
                    continue
                if 'images' not in story:
                    continue
                images = story['images']
                self.image_list = []
                for i in range(len(images)):
                    image_url = prefix + images[i]
                    image_name = episode + '_' + str(i + 1)
                    self.add_to_image_list(image_name, image_url, to_jpg=True)
                self.download_image_list(self.base_folder)
        except Exception as e:
            self.print_exception(e)

    def download_news(self):
        try:
            results = []
            news_obj = self.get_last_news_log_object()
            json_obj = self.get_json(self.PAGE_PREFIX + 'news.json')
            for item in json_obj:
                if 'date' in item and 'id' in item and 'title' in item:
                    date = item['date'].replace('/', '.')
                    title = item['title']
                    id_ = item['id']
                    url = self.PAGE_PREFIX + 'news.html?id=' + id_
                    if news_obj is not None and (news_obj['id'] == url or news_obj['title'] == title
                                                 or date < news_obj['date']):
                        break
                    results.append(self.create_news_log_object(date, title, url))
            success_count = 0
            for result in reversed(results):
                process_result = self.create_news_log_from_news_log_object(result)
                if process_result == 0:
                    success_count += 1
            if len(results) > 0:
                self.create_news_log_cache(success_count, results[0])
        except Exception as e:
            self.print_exception(e, 'News')


# Tantei wa Mou, Shindeiru. Season 2
class Tanmoshi2Download(Fall2026AnimeDownload, NewsTemplate2):
    title = 'Tantei wa Mou, Shindeiru. Season 2'
    keywords = [title, 'The Detective Is Already Dead Season 2', 'tanmoshi', '2nd']
    website = 'https://tanmoshi-anime.jp/Season2/'
    twitter = 'tanteiwamou_'
    hashtags = ['たんもし', 'tanmoshi']
    folder_name = 'tanmoshi2'

    PAGE_PREFIX = website
    FINAL_EPISODE = 13
    IMAGES_PER_EPISODE = 6

    def __init__(self):
        super().__init__()

    def run(self):
        self.download_episode_preview()
        self.download_news()
        self.download_episode_preview_guess()

    def download_episode_preview(self):
        try:
            soup = self.get_soup(self.PAGE_PREFIX + 'story/01.html')
            stories = soup.select('table[summary="List_Type01"] a[href]')
            for story in stories:
                story_url = self.PAGE_PREFIX + story['href'].replace('../', '')
                try:
                    episode = str(int(story.text.replace('#', ''))).zfill(2)
                except:
                    continue
                if self.is_image_exists(episode + '_1'):
                    continue
                if episode == '01':
                    ep_soup = soup
                else:
                    ep_soup = self.get_soup(story_url)
                if ep_soup is not None:
                    images = ep_soup.select('.ph img[src]')
                    self.image_list = []
                    for i in range(len(images)):
                        image_url = self.PAGE_PREFIX + images[i]['src'].split('?')[0]
                        image_url = self.remove_string(image_url, ['../', 'sn_'])
                        image_name = episode + '_' + str(i + 1)
                        self.add_to_image_list(image_name, image_url, to_jpg=True)
                    self.download_image_list(self.base_folder)
        except Exception as e:
            self.print_exception(e)

    def download_news(self):
        self.download_template_news(page_prefix=self.PAGE_PREFIX)

    def download_episode_preview_guess(self, print_url=False):
        self.download_guess_core_sys(self.PAGE_PREFIX, self.FINAL_EPISODE, self.IMAGES_PER_EPISODE, 16, 41, 42, 4,
                                     self.IMAGES_PER_EPISODE, print_url, check_content_length=True,
                                     more_than_amount=19000)


# Tensei shitara Ken deshita II
class Tenken2Download(Fall2026AnimeDownload, NewsTemplate):
    title = 'Tensei shitara Ken deshita II'
    keywords = [title, 'Reincarnated as a Sword Season 2', 'tenken', '2nd']
    website = 'https://tenken-anime.com/'
    twitter = 'tenken_official'
    hashtags = ['転生したら剣でした', '転剣']
    folder_name = 'tenken2'

    PAGE_PREFIX = website
    FINAL_EPISODE = 12
    IMAGES_PER_EPISODE = 6

    def __init__(self):
        super().__init__()

    def run(self):
        self.download_episode_preview()
        self.download_news()

    def download_episode_preview(self):
        template = self.PAGE_PREFIX + 'assets/story/%s/%s.webp'
        try:
            stop = False
            for i in range(self.FINAL_EPISODE):
                episode = str(i + 1).zfill(2)
                if self.is_image_exists(episode + '_1'):
                    continue
                for j in range(self.IMAGES_PER_EPISODE):
                    image_url = template % (str(i + 1), str(j + 1))
                    image_name = episode + '_' + str(j + 1)
                    result = self.download_image(image_url, self.base_folder + '/' + image_name, to_jpg=True)
                    if result == -1:
                        stop = True
                        break
                if stop:
                    break
        except Exception as e:
            self.print_exception(e)

    def download_news(self):
        self.download_template_news(page_prefix=self.PAGE_PREFIX, article_select='article.content-entry',
                                    title_select='h2.entry-title span', date_select='div.entry-date',
                                    id_select=None, id_has_id=True, news_prefix='news.html',
                                    date_func=lambda x: x[0:4] + '.' + x[4:],
                                    a_tag_prefix=self.PAGE_PREFIX + 'news.html#')


# Toaru Anbu no Item
class ToaruItemDownload(Fall2026AnimeDownload, NewsTemplate2):
    title = 'Toaru Anbu no Item'
    keywords = [title, 'A Certain Dark Side Item']
    website = 'https://toaru-project.com/item/'
    twitter = 'toaru_project'
    hashtags = ['とある暗部の少女共棲']
    folder_name = 'toaruitem'

    PAGE_PREFIX = website
    FINAL_EPISODE = 11
    IMAGES_PER_EPISODE = 6

    def __init__(self):
        super().__init__()

    def run(self):
        self.download_episode_preview()
        self.download_news()
        self.download_episode_preview_guess()

    def download_episode_preview(self):
        try:
            soup = self.get_soup(self.PAGE_PREFIX + 'story/01.html')
            stories = soup.select('table[summary="List_Type01"] a[href]')
            for story in stories:
                story_url = self.PAGE_PREFIX + story['href'].replace('../', '')
                try:
                    episode = str(int(story.text.replace('#', ''))).zfill(2)
                except:
                    continue
                if self.is_image_exists(episode + '_1'):
                    continue
                if episode == '01':
                    ep_soup = soup
                else:
                    ep_soup = self.get_soup(story_url)
                if ep_soup is not None:
                    images = ep_soup.select('.ph img[src]')
                    self.image_list = []
                    for i in range(len(images)):
                        image_url = self.PAGE_PREFIX + images[i]['src'].split('?')[0]
                        image_url = self.remove_string(image_url, ['../', 'sn_'])
                        image_name = episode + '_' + str(i + 1)
                        self.add_to_image_list(image_name, image_url, to_jpg=True)
                    self.download_image_list(self.base_folder)
        except Exception as e:
            self.print_exception(e)

    def download_news(self):
        self.download_template_news(page_prefix=self.PAGE_PREFIX)

    def download_episode_preview_guess(self, print_url=False):
        self.download_guess_core_sys(self.PAGE_PREFIX, self.FINAL_EPISODE, self.IMAGES_PER_EPISODE, 13, 21, 29, 3,
                                     self.IMAGES_PER_EPISODE, print_url, check_content_length=True,
                                     more_than_amount=19000)


# Tsuihou sareta Cheat Fuyo Majutsushi wa Kimama na Second Life wo Ouka suru.
class ChiifuyoDownload(Fall2026AnimeDownload, NewsTemplate):
    title = 'Tsuihou sareta Cheat Fuyo Majutsushi wa Kimama na Second Life wo Ouka suru.'
    keywords = [title, 'The Laid-Off Cheat-Granting Mage Enjoys a Second Lease on Life', 'chiifuyo']
    website = 'https://sh-anime.shochiku.co.jp/chiifuyo-anime/'
    twitter = 'chi_fuyo'
    hashtags = ['チー付与']
    folder_name = 'chiifuyo'

    PAGE_PREFIX = website

    def __init__(self):
        super().__init__()

    def run(self):
        self.download_episode_preview()
        self.download_news()

    def download_episode_preview(self):
        try:
            soup = self.get_soup(self.PAGE_PREFIX)
            stories = soup.select('#chf_story_thumb_nav a[href]')
            for story in stories:
                try:
                    episode = ''
                    ep_num = story.select('.num_text')[0].text
                    for a in reversed(ep_num):
                        if a.isnumeric():
                            episode = a + episode
                    if len(episode) == 0:
                        continue
                    episode = str(int(episode)).zfill(2)
                except:
                    continue
                if self.is_image_exists(episode + '_1'):
                    continue
                ep_soup = self.get_soup(story['href'])
                if ep_soup is None:
                    continue
                self.image_list = []
                images = ep_soup.select('.story_thumbs img[src]')
                for i in range(len(images)):
                    image_url = images[i]['src']
                    image_name = episode + '_' + str(i + 1)
                    self.add_to_image_list(image_name, image_url, to_jpg=True)
                self.download_image_list(self.base_folder)
        except Exception as e:
            self.print_exception(e)

    def download_news(self):
        self.download_template_news(page_prefix=self.PAGE_PREFIX, article_select='.news_list_item',
                                    title_select='.title', date_select='.date', id_select='a')
