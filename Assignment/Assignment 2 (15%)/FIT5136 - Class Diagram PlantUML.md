@startuml
left to right direction
skinparam classAttributeIconSize 0
hide methods

class Account {
  accountId: String
  firstName: String
  lastName: String
  email: String
  passwordHash: String
  /accountRole: AccountRole
  accountStatus: AccountStatus
  createdAt: DateTime
}

class Student {
  studentId: String
  phoneNumber: String [0..1]
  /hasCompletedFirstBooking: Boolean
}

class Admin {
  isDefaultAdmin: Boolean
}

class StudentWallet {
  walletId: String
  balanceAUD: Decimal = 1000.00
  currency: String = "AUD"
}

class MoneyTransaction {
  transactionId: String
  transactionType: TransactionType
  amountAUD: Decimal
  balanceAfterAUD: Decimal
  occurredAt: DateTime
  referenceDescription: String [0..1]
}

class Building {
  buildingId: String
  buildingName: String
  campus: String
  locationDescription: String [0..1]
}

class Room {
  roomId: String
  roomName: String
  capacity: Integer
  baseRateAUDPerHour: Decimal = 10.00 {readOnly}
  standardEquipmentDescription: String
  roomCharacteristics: String [0..1]
  roomRecordStatus: RoomRecordStatus
}

class OpeningHours {
  openingHoursId: String
  dayOfWeek: DayOfWeek
  openingTime: Time
  closingTime: Time
}

class TimeSlot {
  date: Date
  startTime: Time
  endTime: Time
  /durationHours: Decimal
}

class Booking {
  bookingId: String
  bookingStatus: BookingStatus
  /roomFeeAUD: Decimal
  packageHoursApplied: Decimal = 0.0
  createdAt: DateTime
  checkInTime: DateTime [0..1]
  checkOutTime: DateTime [0..1]
}

class CancellationRecord {
  cancellationId: String
  cancelledAt: DateTime
  /isLateCancellation: Boolean
  reason: String [0..1]
}

class StrikeRecord {
  strikeId: String
  strikeType: StrikeType
  occurredAt: DateTime
  reason: String [0..1]
}

class BookingBan {
  banId: String
  startDate: Date
  endDate: Date
  banStatus: BanStatus
  reason: String [0..1]
}

class PackageEntitlement {
  entitlementId: String
  purchasedHours: Decimal = 12.0
  hoursRemaining: Decimal
  priceAUD: Decimal = 100.00
  purchasedAt: DateTime
  entitlementStatus: EntitlementStatus
}

class PromoCode {
  promoCode: String
  eligibilityRuleDescription: String
  discountRuleDescription: String [0..1]
  active: Boolean
}

class PromoCodeRedemption {
  redemptionId: String
  redeemedAt: DateTime
  appliedAmountAUD: Decimal [0..1]
  eligibilityChecked: Boolean
}

class EquipmentBundle {
  bundleId: String
  bundleName: String
  includedItemsDescription: String
  depositAmountAUD: Decimal = 100.00
}

class EquipmentDeposit {
  depositId: String
  amountAUD: Decimal = 100.00
  depositStatus: DepositStatus
  heldAt: DateTime
  refundedAt: DateTime [0..1]
  damageDeductedAUD: Decimal = 0.00
  damageDescription: String [0..1]
}

class EntitlementUsage {
  usageId: String
  hoursApplied: Decimal
  usedAt: DateTime
}

enum AccountRole {
  STUDENT
  ADMIN
}

enum AccountStatus {
  ACTIVE
  INACTIVE
}

enum RoomRecordStatus {
  ACTIVE
  RETIRED
}

enum BookingStatus {
  CONFIRMED
  CANCELLED
  CHECKED_IN
  CHECKED_OUT
  NO_SHOW
}

enum TransactionType {
  TOP_UP
  BOOKING_PAYMENT
  EQUIPMENT_DEPOSIT_HOLD
  EQUIPMENT_DEPOSIT_REFUND
  EQUIPMENT_DAMAGE_DEDUCTION
  PACKAGE_PURCHASE
}

enum EntitlementStatus {
  ACTIVE
  EXHAUSTED
  EXPIRED
}

enum DepositStatus {
  HELD
  REFUNDED
  PARTIALLY_DEDUCTED
  FULLY_DEDUCTED
}

enum StrikeType {
  LATE_CANCELLATION
  NO_SHOW
}

enum BanStatus {
  ACTIVE
  EXPIRED
}

enum DayOfWeek {
  MONDAY
  TUESDAY
  WEDNESDAY
  THURSDAY
  FRIDAY
  SATURDAY
  SUNDAY
}

Student --|> Account
Admin --|> Account

Student "1" *-- "1" StudentWallet : owns
StudentWallet "1" *-- "0..*" MoneyTransaction : records

Student "1" -- "0..*" Booking : makes
Student "1" *-- "0..*" PackageEntitlement : owns
Student "1" -- "0..*" PromoCodeRedemption : redeems
Student "1" -- "0..*" StrikeRecord : receives
Student "1" -- "0..*" BookingBan : may receive

Building "1" o-- "0..*" Room : contains
Room "1" *-- "1..*" OpeningHours : defines operating hours
Room "1" -- "0..*" Booking : is reserved by
Booking "1" *-- "1" TimeSlot : occurs during

Booking "1" *-- "0..1" CancellationRecord : has cancellation
CancellationRecord "1" -- "0..1" StrikeRecord : may create late strike
Booking "1" -- "0..1" StrikeRecord : may create no-show strike
BookingBan "0..1" -- "3..*" StrikeRecord : triggered by accumulated strikes

Booking "1" *-- "0..1" EntitlementUsage : records package usage
PackageEntitlement "1" -- "0..*" EntitlementUsage : is consumed by
PackageEntitlement "0..1" -- "1" MoneyTransaction : purchase recorded by

PromoCode "1" -- "0..*" PromoCodeRedemption : authorises
Booking "1" -- "0..1" PromoCodeRedemption : applies

Booking "0..*" -- "0..*" EquipmentBundle : requests
Booking "1" *-- "0..1" EquipmentDeposit : holds optional deposit
EquipmentDeposit "0..1" -- "0..*" MoneyTransaction : is recorded by

Booking "0..1" -- "0..*" MoneyTransaction : is referenced by

Admin "0..*" -- "0..*" Room : manages room records
Admin "0..*" -- "0..*" Booking : updates check-in/check-out status

note right of Account
accountRole is derived from the concrete subclass:
Student accounts route to student functions;
Admin accounts route to admin functions.
Only Student and Admin roles are supported.
end note

note right of Room
RoomRecordStatus is not bookable availability.
For a selected slot, availability is derived from:
1. OpeningHours
2. existing Booking records
3. conflict and duplicate-booking rules.
The base room rate remains fixed at AUD 10/hour.
end note

note bottom of TimeSlot
A valid booking duration must be at least 1 hour
and must use 0.5-hour increments.
The booking date must be within the permitted
3-week advance booking window.
end note

note bottom of Booking
A Booking is created only after final confirmation.
Before confirmation, no Booking, fund deduction,
package-hour deduction, or deposit hold should exist.
Each Student can hold at most 3 active future bookings.
end note

note bottom of StrikeRecord
A late cancellation or no-show creates one StrikeRecord.
Accumulated strikes can trigger a 3-month BookingBan.
end note

note bottom of EquipmentBundle
Additional equipment is modelled as one requestable bundle,
not as separately managed inventory.
end note

@enduml