import logging, random

from .database import get_session
from .models import Base, User, Player, Evaluate, Comment, AnalyticsEvent
from sqlalchemy import func
from datetime import datetime, timedelta

# Set up logging
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
handler = logging.StreamHandler()
formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
handler.setFormatter(formatter)
logger.addHandler(handler)


def update_user(chat_id: str, **kwargs):
    session = get_session()
    user = session.query(User).filter(User.chat_id == chat_id).first()
    if user:
        for attr, value in kwargs.items():
            if value is not None:
                setattr(user, attr, value)
        logger.info(f"User {chat_id} updated with values {kwargs}")
        session.commit()
        session.close()
    else:
        new_user = User(chat_id=chat_id)
        session.add(new_user)
        logger.info(f"New user {chat_id} added")
        session.commit()
        session.close()


def validate_user(chat_id: str) -> bool:
    session = get_session()
    user = session.query(User).filter(User.chat_id == chat_id).first()
    session.close()
    if not user:
        return False
    else:
        # check that all required fields are filled
        if None in [user.player_id]:
            return False
        else:
            return True


def get_user_info(chat_id: str) -> User:
    session = get_session()
    user = session.query(User).filter(User.chat_id == chat_id).first()
    session.close()
    if user:
        return user
    else:
        return None


def check_player_exists(player_id: str) -> bool:
    session = get_session()
    try:
        exists = session.query(Player).filter(Player.player_id == player_id).first() is not None
        logger.info(f"Player with player_id {player_id} exists: {exists}")
        return exists
    except Exception as e:
        logger.error(f"Error checking player existence: {e}")
        return False
    finally:
        session.close()


def update_player(player_id: str, **kwargs):
    session = get_session()
    player = session.query(Player).filter(Player.player_id == player_id).first()
    if player:
        for attr, value in kwargs.items():
            if value is not None:
                setattr(player, attr, value)
        logger.info(f"Player {player_id} updated with values {kwargs}")
        session.commit()
        session.close()
    else:
        new_player = Player(player_id=player_id)
        session.add(new_player)
        logger.info(f"New player {player_id} added")
        
        player = session.query(Player).filter(Player.player_id == player_id).first()
        for attr, value in kwargs.items():
            if value is not None:
                setattr(player, attr, value)
        logger.info(f"Player {player_id} updated with values {kwargs}")

        session.commit()
        session.close()


def check_last_match(player_id, last_match):
    session = get_session()
    try:
        player = session.query(Player).filter(Player.player_id == player_id).first()
        
        if not player:
            return False
            
        return player.last_match == last_match
        
    except Exception as e:
        logger.error(f"Error comparing last_match for {player_id}: {e}")
        return False
    finally:
        session.close()


def get_player_info(player_id):
    session = get_session()
    player = session.query(Player).filter(Player.player_id == player_id).first()
    session.close()
    if player:
        return player
    else:
        return None


def check_evaluate(chat_id: str, player_id: str) -> bool:
    session = get_session()
    try:        
        exists = session.query(Evaluate).filter(
            Evaluate.chat_id == chat_id,
            Evaluate.player_id == player_id
        ).first() is not None
        
        logger.info(f"Evaluate record with chat_id={chat_id}, player_id={player_id} exists: {exists}")
        return exists
        
    except Exception as e:
        logger.error(f"Error checking evaluate existence: {e}")
        return False
    finally:
        session.close()
        
def add_evaluate(chat_id, player_id, rating):
    session = get_session()
    try:    
        existing = session.query(Evaluate).filter(
            Evaluate.chat_id == chat_id,
            Evaluate.player_id == player_id
        ).first()
        
        if existing:
            logger.warning(f"Evaluate record with chat_id={chat_id}, player_id={player_id} already exists")
            return False
        
        new_evaluate = Evaluate(
            chat_id=chat_id,
            player_id=player_id,
            evaluate=rating
        )
        
        session.add(new_evaluate)
        session.commit()
        
        logger.info(f"Created new evaluate record: chat_id={chat_id}, player_id={player_id}, rating={rating}")
        return True
        
    except Exception as e:
        logger.error(f"Error creating evaluate record: {e}")
        session.rollback()
        return False
    finally:
        session.close()
        
def get_rating(chat_id: str, player_id: str) -> int:
    session = get_session()
    try:        
        evaluate_record = session.query(Evaluate).filter(
            Evaluate.chat_id == chat_id,
            Evaluate.player_id == player_id
        ).first()
        
        if evaluate_record:
            rating = evaluate_record.evaluate
            logger.info(f"Found rating for chat_id={chat_id}, player_id={player_id}: {rating}")
            return rating if rating is not None else 0
        else:
            logger.warning(f"No evaluate record found for chat_id={chat_id}, player_id={player_id}")
            return 0
        
    except Exception as e:
        logger.error(f"Error getting evaluate rating: {e}")
        return 0
    finally:
        session.close()


def get_comments_player(player_id):
    session = get_session()
    try:
        comments = (
            session.query(Comment)
            .filter(Comment.player_id == player_id)
            .order_by(Comment.id_comment.desc())
            .all()
        )

        logger.info(
            f"Found {len(comments)} comments for player_id={player_id}"
        )

        return comments

    except Exception as e:
        logger.error(f"Error getting comments: {e}")
        return []

    finally:
        session.close()


def add_comment(chat_id, player_id, comment):
    session = get_session()

    try:
        if len(comment) > 500:
            logger.warning(
                f"Comment too long from {chat_id}"
            )
            return False

        new_comment = Comment(
            chat_id=chat_id,
            player_id=player_id,
            text_comment=comment
        )

        session.add(new_comment)

        player = (
            session.query(Player)
            .filter(Player.player_id == player_id)
            .first()
        )

        if player:
            player.cout_comments = (
                (player.cout_comments or 0) + 1
            )

        session.commit()

        logger.info(
            f"Comment added: chat_id={chat_id}, "
            f"player_id={player_id}"
        )

        return True

    except Exception as e:
        logger.error(f"Error adding comment: {e}")
        session.rollback()
        return False

    finally:
        session.close()


def get_random_player():
    """Get a random player_id from the players table"""
    session = get_session()
    try:
        # Get count of players
        count = session.query(Player).count()
        
        if count == 0:
            logger.warning("No players found in the database")
            return None
        
        # Get random player using random offset
        random_offset = random.randint(0, count - 1)
        random_player = session.query(Player.player_id).offset(random_offset).first()
        
        if random_player:
            player_id = random_player.player_id
            logger.info(f"Random player selected: {player_id}")
            return player_id
        else:
            logger.warning("Failed to get random player")
            return None
            
    except Exception as e:
        logger.error(f"Error getting random player: {e}")
        return None
    finally:
        session.close()

def log_event(
    username: str,
    chat_id: int,
    event_type: str,
    event_name: str
):
    session = get_session()

    try:
        event = AnalyticsEvent(
            username=username,
            chat_id=chat_id,
            event_type=event_type,
            event_name=event_name
        )

        session.add(event)
        session.commit()

    except Exception as e:
        logger.error(f"Error logging event: {e}")
        session.rollback()

    finally:
        session.close()


def get_stats():
    session = get_session()

    try:
        today = datetime.utcnow().date()

        start_day = datetime.combine(
            today,
            datetime.min.time()
        )

        end_day = datetime.combine(
            today,
            datetime.max.time()
        )

        # Сообщения за день
        messages_today = session.query(
            AnalyticsEvent
        ).filter(
            AnalyticsEvent.event_type == "message",
            AnalyticsEvent.created_at >= start_day,
            AnalyticsEvent.created_at <= end_day
        ).count()

        # Уникальные пользователи за день
        unique_users_today = session.query(
            AnalyticsEvent.username
        ).filter(
            AnalyticsEvent.created_at >= start_day,
            AnalyticsEvent.created_at <= end_day
        ).distinct().count()

        # Все пользователи
        total_users = session.query(User).count()

        # Пользовались сегодня
        active_today = session.query(
            AnalyticsEvent.username
        ).filter(
            AnalyticsEvent.created_at >= start_day,
            AnalyticsEvent.created_at <= end_day
        ).distinct().count()

                # Сколько раз искали игроков сегодня
        find_player_today = session.query(
            AnalyticsEvent
        ).filter(
            AnalyticsEvent.created_at >= start_day,
            AnalyticsEvent.created_at <= end_day,
            AnalyticsEvent.event_name == "Найти игрока"
        ).count()

        # Сколько раз нажимали Скролл игроков
        scroll_players_today = session.query(
            AnalyticsEvent
        ).filter(
            AnalyticsEvent.created_at >= start_day,
            AnalyticsEvent.created_at <= end_day,
            AnalyticsEvent.event_name == "Скролл игроков"
        ).count()
        
        # Популярные кнопки
        popular_buttons = (
            session.query(
                AnalyticsEvent.event_name,
                func.count(
                    AnalyticsEvent.id
                ).label("count")
            )
            .filter(
                AnalyticsEvent.event_type == "button"
            )
            .group_by(
                AnalyticsEvent.event_name
            )
            .order_by(
                func.count(
                    AnalyticsEvent.id
                ).desc()
            )
            .limit(5)
            .all()
        )

        return {
            "messages_today":
                messages_today,

            "unique_users_today":
                unique_users_today,

            "total_users":
                total_users,

            "active_today":
                active_today,

            "find_player_today":
                find_player_today,

            "scroll_players_today":
                scroll_players_today,

            "popular_buttons":
                popular_buttons
        }

    except Exception as e:
        logger.error(
            f"Error getting stats: {e}"
        )
        return None

    finally:
        session.close()
# def get_all_users():
#     session = get_session()
#     try:
#         users = session.query(User).all()
#         session.close()
#         return users
#     finally:
#         session.close()