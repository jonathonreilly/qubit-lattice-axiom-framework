use strict;
use warnings;
use FindBin;
use Digest::SHA qw(sha256_hex);
chdir $FindBin::Bin or die $!;
sub slurp {
    my ($name) = @_;
    open my $f, '<:raw', $name or die "$name $!";
    local $/;
    my $data = <$f> // '';
    close $f or die $!;
    return $data;
}
my $book = slurp('../build.md');
my $tot = 0;
for my $id (qw(Radial Grid Wall First Face Weight Loop)) {
    my $log = slurp("$id.log");
    my $src = slurp("$id.lean");
    die "unexpected stderr $id" if length slurp("$id.stderr");
    my $mem = $log =~ s/\A(\d+)% free\n// ? $1 : -1;
    die "bad memory in $id" unless $mem >= 40;
    die "unexpected proof construct $id" if $src =~ /\b(?:native_decide|sorry|admit|axiom|unsafe)\b/;
    my @theorems = $src =~ /^theorem\s+(\w+)/mg;
    my @reports = $src =~ /^#print axioms\s+(\w+)/mg;
    die "mismatch $id" unless @reports && "@reports" eq "@theorems";
    my $expected = join '',map { "'$_' does not depend on any axioms\n" } @theorems;
    die "unexpected output $id" unless $expected eq $log;
    my $idx = index $book, $log;
    die "missing verbatim copy $id" if $idx < 0;
    my $line = 1 + (substr($book, 0, $idx) =~ tr/\n//);
    print "$id  free=$mem%  statements=".scalar(@reports)."  build.md L$line  sha256=".sha256_hex($src)."\n";
    $tot += @reports;
}
print "Total verbatim axiom reports $tot\n";
