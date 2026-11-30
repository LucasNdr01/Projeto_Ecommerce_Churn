from pydantic import BaseModel
from typing import Optional


class ClienteInput(BaseModel):
    Tenure: Optional[float] = None
    PreferredLoginDevice: Optional[str] = None
    CityTier: Optional[int] = None
    WarehouseToHome: Optional[float] = None
    PreferredPaymentMode: Optional[str] = None
    Gender: Optional[str] = None
    HourSpendOnApp: Optional[float] = None
    NumberOfDeviceRegistered: Optional[int] = None
    PreferedOrderCat: Optional[str] = None
    SatisfactionScore: Optional[int] = None
    MaritalStatus: Optional[str] = None
    NumberOfAddress: Optional[int] = None
    Complain: Optional[int] = None
    OrderAmountHikeFromlastYear: Optional[float] = None
    CouponUsed: Optional[float] = None
    OrderCount: Optional[float] = None
    DaySinceLastOrder: Optional[float] = None
    CashbackAmount: Optional[float] = None
