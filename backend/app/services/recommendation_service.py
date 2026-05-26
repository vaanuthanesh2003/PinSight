from collections import Counter

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.pin import Pin
from app.models.pin_save import PinSave
from app.models.user import User


class RecommendationService:
    @staticmethod
    def _parse_tags(tags: str | None) -> set[str]:
        if not tags:
            return set()

        return {
            tag.strip().lower()
            for tag in tags.split(",")
            if tag.strip()
        }

    @staticmethod
    def get_recommendations_for_user(
        db: Session,
        current_user: User,
        limit: int = 20,
    ) -> list[dict]:
        saved_pin_rows = (
            db.query(Pin)
            .join(PinSave, PinSave.pin_id == Pin.id)
            .filter(PinSave.user_id == current_user.id)
            .all()
        )

        user_tag_counter: Counter[str] = Counter()

        for saved_pin in saved_pin_rows:
            user_tag_counter.update(
                RecommendationService._parse_tags(saved_pin.tags)
            )

        if not user_tag_counter:
            return []

        user_tags = set(user_tag_counter.keys())

        already_saved_pin_ids = {
            pin_id
            for (pin_id,) in (
                db.query(PinSave.pin_id)
                .filter(PinSave.user_id == current_user.id)
                .all()
            )
        }

        candidate_pins = (
            db.query(Pin)
            .filter(
                Pin.id.notin_(already_saved_pin_ids)
                if already_saved_pin_ids
                else True
            )
            .order_by(Pin.created_at.desc())
            .limit(200)
            .all()
        )

        recommendations: list[dict] = []

        for pin in candidate_pins:
            pin_tags = RecommendationService._parse_tags(pin.tags)
            matched_tags = sorted(user_tags.intersection(pin_tags))

            if not matched_tags:
                continue

            score = sum(user_tag_counter[tag] for tag in matched_tags)

            recommendations.append(
                {
                    "pin": pin,
                    "reason": {
                        "matched_tags": matched_tags,
                        "score": score,
                    },
                }
            )

        recommendations.sort(
            key=lambda item: item["reason"]["score"],
            reverse=True,
        )

        return recommendations[:limit]

    @staticmethod
    def get_popular_pins(
        db: Session,
        limit: int = 20,
    ) -> list[dict]:
        rows = (
            db.query(
                Pin,
                func.count(PinSave.id).label("save_count"),
            )
            .outerjoin(PinSave, PinSave.pin_id == Pin.id)
            .group_by(Pin.id)
            .order_by(func.count(PinSave.id).desc(), Pin.created_at.desc())
            .limit(limit)
            .all()
        )

        return [
            {
                "pin": pin,
                "save_count": int(save_count),
            }
            for pin, save_count in rows
        ]